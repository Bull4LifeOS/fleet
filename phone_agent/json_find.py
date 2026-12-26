"""The finder of JSON: the objects a model wrote among its words."""
import json

_raw = json.JSONDecoder().raw_decode


def find_all(text):
    """Every outermost JSON object in the text, from left to right."""
    found = []
    i = 0
    while True:
        i = text.find("{", i)
        if i < 0:
            return found
        try:
            obj, end = _raw(text, i)
        except Exception:
            i += 1  # a brace that is no JSON: the search goes on right behind it
        else:
            found.append(obj)  # a value that starts with { is always a dict
            i = end


def find(text, needs=()):
    """The first JSON object in the text that has all the names in needs, or None."""
    for obj in find_all(text):
        if all(name in obj for name in needs):
            return obj
    return None
