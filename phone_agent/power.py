"""The phone's heat and battery, and the one line at which work rests.

An app's shell may not ask Android for the battery, so two sources are read: a small file that the phone's app (or a shell
loop) keeps fresh, and the kernel's own battery thermometer where it is open. A reading that is missing or old means REST:
the phone never works blind."""
import glob
import json
import os
import time

from .settings import read_json, write_json, write_text


def thermal_c(root="/sys/class/thermal"):
    """the battery's temperature from the kernel in C, or None"""
    for zone in sorted(glob.glob(os.path.join(root, "thermal_zone*"))):
        try:
            with open(os.path.join(zone, "type"), encoding="utf-8") as fh:
                if fh.read().strip().lower() != "battery":
                    continue
            with open(os.path.join(zone, "temp"), encoding="utf-8") as fh:
                v = float(fh.read().strip())
        except (OSError, ValueError):
            continue
        c = v / 1000.0 if abs(v) >= 1000 else v
        if -30 < c < 90:
            return c
    return None


def read(conf, now=None, root="/sys/class/thermal"):
    """-> {"level", "temp_c", "charging"}; each is None when nobody told it lately. The hotter of two temperatures counts"""
    now = time.time() if now is None else now
    doc = read_json(conf["power_file"], {}) if conf["power_file"] else {}
    doc = doc if isinstance(doc, dict) else {}
    try:
        fresh = 0 <= now - float(doc.get("at")) + 5 <= conf["power_max_age_s"] + 5
    except (TypeError, ValueError):
        fresh = False
    doc = doc if fresh else {}

    def num(k):
        v = doc.get(k)
        return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else None
    temps = [t for t in (num("temp_c"), thermal_c(root)) if t is not None]
    return {"level": num("level"), "temp_c": max(temps) if temps else None, "charging": doc.get("charging")}


def take(conf, text):
    """the reading an app hands in with its beat -> "" when it is written, else why not. Only a file in the phone's own folder is
    written, only its four values. With a "word" the app opens its own door to the model: the word becomes this phone's pass file"""
    try:
        doc = json.loads(text)
        at = float(doc["at"])
    except (ValueError, TypeError, KeyError):
        return "the reading does not read"
    own = os.path.realpath(conf["base"]) + os.sep
    path, words = (os.path.realpath(conf[k]) if conf[k] else "" for k in ("power_file", "pass_file"))
    if not path.startswith(own):
        return "the reading's file is not in this agent's folder"
    word = doc.get("word")
    if word:
        if not isinstance(word, str) or not words.startswith(own):
            return "the word's file is not in this agent's folder"
        write_text(words, word + "\n")
    write_json(path, {"level": doc.get("level"), "temp_c": doc.get("temp_c"), "charging": doc.get("charging"), "at": at})
    return ""


def rests(conf, p, resting):
    """one step of the gate with its hysteresis -> (rest?, why). Stops at stop_c or under stop_pct, comes back below resume_c
    with resume_pct or more"""
    t, lv = p["temp_c"], p["level"]
    if t is None or lv is None:
        return True, "no fresh reading of the " + ("heat" if t is None else "battery")
    hot, low = (conf["resume_c"], conf["resume_pct"]) if resting else (conf["stop_c"], conf["stop_pct"])
    if t >= hot:
        return True, "%.1f C" % t
    if lv < low:
        return True, "battery %d %%" % lv
    return False, ""
