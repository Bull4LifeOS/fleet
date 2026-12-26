"""Is there memory left for one more agent.

read() turns the text of /proc/meminfo into whole-megabyte readings;
room() tells how many more agents may start within what must stay free.
"""


def read(text):
    """Parse /proc/meminfo text into MB readings, None where unknown."""
    kb = {}
    for line in text.splitlines():
        key, _, rest = line.partition(":")
        if not rest.strip():
            continue
        value = rest.split()[0]
        try:
            kb[key.strip()] = int(value)
        except ValueError:
            continue

    def mb(name):
        if name not in kb:
            return None
        return kb[name] // 1024

    return {
        "total_mb": mb("MemTotal"),
        "available_mb": mb("MemAvailable"),
        "swap_free_mb": mb("SwapFree"),
    }


def room(reading, need_mb, keep_mb):
    """How many agents of need_mb may start while keep_mb stays available."""
    if need_mb <= 0:
        raise ValueError("need_mb must be a positive number of MB")
    available = (reading or {}).get("available_mb")
    if available is None:
        return 0
    return max(0, (available - keep_mb) // need_mb)
