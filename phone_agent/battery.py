"""What the phone says about its battery: read it, and say it in one line."""
import json
import math
import re

CHARGING_STATUS = {2, 5}               # dumpsys status numbers that mean charging
CHARGING_WORDS = ("CHARGING", "FULL")  # the same, in the words of termux-battery-status
PLUGGED_LINES = (                      # the dumpsys lines that say how it is plugged in
    ("AC powered", "ac"),
    ("USB powered", "usb"),
    ("Wireless powered", "wireless"),
)
PLUGGED_WORDS = (                      # the words of Termux that say the same
    ("USB", "usb"),
    ("AC", "ac"),
    ("WIRELESS", "wireless"),
)
PAIR = re.compile(r"^[ \t]*([^\n:]+):[ \t]*(.*?)[ \t]*$", re.M)


def read(text):
    """One reading of the battery from what dumpsys battery or termux-battery-status printed.

    Gives {"percent", "temp_c", "plugged", "charging"}; a value that is missing
    or makes no sense is None.
    """
    data = _json_object(text)
    if data is not None:
        return _from_termux(data)
    return _from_dumpsys(_pairs(text or ""))


def line(reading):
    """The reading as one short line for a person."""
    r = reading or {}
    return ", ".join((
        _percent_words(r.get("percent")),
        _temp_words(r.get("temp_c")),
        _charge_words(r.get("charging"), r.get("plugged")),
    ))


def _from_dumpsys(pairs):
    """The reading from the "name: value" lines of dumpsys battery."""
    return {
        "percent": _percent(pairs.get("level"), pairs.get("scale")),
        "temp_c": _temp_c(pairs.get("temperature"), tenths=True),
        "plugged": _plugged_lines(pairs),
        "charging": _charging_status(pairs.get("status")),
    }


def _from_termux(data):
    """The reading from the JSON object of termux-battery-status."""
    return {
        "percent": _percent(data.get("percentage"), 100),
        "temp_c": _temp_c(data.get("temperature")),
        "plugged": _plugged_word(data.get("plugged")),
        "charging": _charging_word(data.get("status")),
    }


def _json_object(text):
    """The text as a JSON object, or None when it is not one."""
    try:
        data = json.loads(text)
    except (TypeError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def _pairs(text):
    """Every "name: value" line of the text, as a dict."""
    return {name.strip(): value for name, value in PAIR.findall(text)}


def _number(value):
    """The value as a finite number, or None when it is not one."""
    try:
        n = float(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return n if math.isfinite(n) else None


def _percent(level, scale):
    """The percent, 0 to 100, worked out from level and scale."""
    level_n, scale_n = _number(level), _number(scale)
    if level_n is None or not scale_n:
        return None
    p = level_n * 100 / scale_n
    if not 0 <= p <= 100:
        return None
    return int(p) if p.is_integer() else round(p, 1)


def _temp_c(value, tenths=False):
    """The temperature in C with one decimal; dumpsys gives tenths of a degree."""
    n = _number(value)
    return None if n is None else round(n / 10 if tenths else n, 1)


def _plugged_lines(pairs):
    """ac, usb or wireless, by the powered lines of dumpsys."""
    for name, kind in PLUGGED_LINES:
        if pairs.get(name, "").strip().lower() == "true":
            return kind
    return None


def _plugged_word(word):
    """ac, usb or wireless, by the plugged word of Termux."""
    w = "" if word is None else str(word).upper()
    for part, kind in PLUGGED_WORDS:
        if part in w:
            return kind
    return None


def _charging_status(text):
    """True or False by a dumpsys status number, or None when it says nothing."""
    if text is None or not str(text).strip():
        return None
    n = _number(text)
    return None if n is None else n in CHARGING_STATUS


def _charging_word(word):
    """True or False by the status word of Termux, or None when it says nothing."""
    w = "" if word is None else str(word).strip().upper()
    return None if not w else w in CHARGING_WORDS


def _percent_words(percent):
    """The percent for a person, or battery unknown."""
    n = _number(percent)
    if n is None:
        return "battery unknown"
    return f"{int(n)} %" if n.is_integer() else f"{n:.1f} %"


def _temp_words(temp_c):
    """The temperature for a person, or heat unknown."""
    n = _number(temp_c)
    return "heat unknown" if n is None else f"{n:.1f} C"


def _charge_words(charging, plugged):
    """Whether it charges for a person, with how it is plugged in."""
    if charging is True:
        words = "charging"
    elif charging is False:
        words = "on battery" if plugged is None else "plugged in, not charging"
    else:
        words = "charge unknown"
    if plugged is not None:
        words += f" ({plugged})"
    return words
