"""superleader.effort_scale - size the team for a row from the kind of work it is.

Routing (``superleader/routing.py``) picks the seat a row goes to; this module picks
how many agents the row gets. The rule from the cost-and-routing reference: a simple
fact is one agent and a few calls, a comparison is two to four agents, complex
research is more than ten with clear splits, and when the kind is unknown start with
the smaller number - one agent. Every count passes a cap, so no row ever spawns an
uncapped swarm of sub-agents.

A kind is a plain string ('fact', 'compare', 'research') or a board row dict
carrying ``kind``; anything unrecognised counts as one agent.
"""


# Agents for one row per kind, before the cap.
BASE = {
    'fact': 1,      # one lookup: one agent and a few calls
    'compare': 3,   # two to four agents, one per pair, the lead summarises
    'research': 12,  # more than ten, split clearly
}

# The default cap on agents for one row.
DEFAULT_CAP = 12

# Spellings a brief may use, mapped onto the kinds above.
ALIASES = {
    'fact': 'fact',
    'facts': 'fact',
    'lookup': 'fact',
    'question': 'fact',
    'simple': 'fact',
    'compare': 'compare',
    'comparison': 'compare',
    'choose': 'compare',
    'decide': 'compare',
    'tradeoff': 'compare',
    'research': 'research',
    'survey': 'research',
    'explore': 'research',
    'investigate': 'research',
    'study': 'research',
    'deep_dive': 'research',
}


def _kind_of(kind):
    """The canonical kind for ``kind`` (a string or a row dict), or None."""
    if isinstance(kind, dict):
        kind = kind.get('kind')
    if kind is None:
        return None
    text = str(kind).strip().lower().replace('-', '_').replace(' ', '_')
    if not text:
        return None
    return ALIASES.get(text)


def _cap_value(cap):
    """``cap`` as a whole number of agents, never below one.

    A cap that is missing or is not a number falls back to ``DEFAULT_CAP``; a cap
    of zero or less means one agent, because a row always needs a builder.
    """
    if cap is None:
        cap = DEFAULT_CAP
    try:
        number = int(cap)
    except (TypeError, ValueError):
        return DEFAULT_CAP
    return number if number >= 1 else 1


def kinds():
    """The known kinds, lightest first."""
    return tuple(sorted(BASE, key=lambda k: (BASE[k], k)))


def base_for(kind):
    """The uncapped agent count for ``kind``; an unknown kind is one agent."""
    return BASE.get(_kind_of(kind), 1)


def agents_for(kind, cap=DEFAULT_CAP):
    """The number of agents a row of ``kind`` gets, never above ``cap``.

    A fact is one agent, a comparison is two to four, complex research is more
    than ten, and every one of them is capped. An unknown kind - including a
    missing one - is one agent, the smaller number, so an unclear brief never
    buys a swarm.
    """
    limit = _cap_value(cap)
    count = base_for(kind)
    return count if count < limit else limit


def plan(rows, cap=DEFAULT_CAP):
    """Map each row id to the agent count for its kind, capped like ``agents_for``.

    A row may be a dict with ``id`` and ``kind``, or a plain id, in which case its
    kind is unknown and it gets one agent.
    """
    result = {}
    for row in list(rows or []):
        rid = row.get('id') if isinstance(row, dict) else row
        result[rid] = agents_for(row, cap)
    return result