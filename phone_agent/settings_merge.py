"""A person's settings over the program's own: nested merge and the changed places."""


def merge(own, over):
    """A new dict: what stands in over goes over own.

    Dicts are merged into each other at every depth, any other value (a list, too)
    is replaced whole, and None in over takes the name out. A dict only over has
    counts as it is, without the names in it that are None, at any depth.
    Neither dict given is touched, and the answer shares no dict or list with them.
    """
    out = {}
    for k, v in own.items():
        if k in over and over[k] is None:
            continue                                  # over takes the name out
        out[k] = _copy(v)
    for k, v in over.items():
        if v is None:
            continue
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = merge(out[k], v)                 # dicts join at this depth
        elif isinstance(v, dict):
            out[k] = _strip(v)                        # a dict only over has, None names gone
        else:
            out[k] = _copy(v)                         # replaced whole
    return out


def changed(own, over):
    """Sorted dotted paths whose value is another after the merge.

    The deepest place that differs; a dict that came or went counts as one place.
    A name with a point in it is written in quotes: a."b.c".
    """
    places = []
    _diff(own, over, "", places)
    return sorted(places)


def _diff(own, over, path, places):
    for k, v in own.items():
        here = path + _name(k)
        if k not in over:
            continue                                  # over says nothing: it stays
        w = over[k]
        if w is None:
            places.append(here)                       # the name goes out
        elif isinstance(v, dict) and isinstance(w, dict):
            _diff(v, w, here + ".", places)
        elif isinstance(v, dict) or isinstance(w, dict):
            places.append(here)                       # a dict came or went, as one place
        elif not _same(v, w):
            places.append(here)
    for k in over:
        if k not in own and over[k] is not None:
            places.append(path + _name(k))            # a name came in, as one place


def _name(k):
    """The name as it stands in a path, in quotes when it holds a point."""
    return f'"{k}"' if "." in k else str(k)


def _same(x, y):
    """Whether two values are the same, with one and True counted as another."""
    if isinstance(x, dict) and isinstance(y, dict):
        return x.keys() == y.keys() and all(_same(x[k], y[k]) for k in x)
    if isinstance(x, list) and isinstance(y, list):
        return len(x) == len(y) and all(_same(a, b) for a, b in zip(x, y))
    if isinstance(x, (dict, list)) or isinstance(y, (dict, list)):
        return False
    return type(x) is type(y) and x == y


def _copy(v):
    """A copy of a value that shares no dict or list with the given one."""
    if isinstance(v, dict):
        return {k: _copy(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_copy(x) for x in v]
    return v


def _strip(v):
    """A copy of a value without the names in it that are None, at any depth."""
    if isinstance(v, dict):
        return {k: _strip(x) for k, x in v.items() if x is not None}
    if isinstance(v, list):
        return [_strip(x) for x in v]
    return v
