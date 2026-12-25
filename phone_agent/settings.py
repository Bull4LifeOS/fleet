"""Where the phone's own settings and folders are.

Nothing of one phone stands in this repository: the address of the model door, the model's name and the file that holds the
phone's own pass are read from <base>/config.json, which lives on the phone alone."""
import json
import os

DEFAULTS = {
    "door_url": "",            # an OpenAI-compatible address (.../chat/completions is added by the agent program)
    "model": "",
    "pass_file": "",           # a file that holds this phone's own pass for the door; its value is never read or logged here
    "context": 131072,
    "agent_cmd": [],           # the agent program, e.g. ["node", "--max-old-space-size=512", ".../dist/bundle/cli.js"]
    "tools": "read,bash,edit,write",
    "power_file": "",          # {"level": %, "temp_c": C, "charging": bool, "at": epoch s}, written by the phone's app or shell
    "power_max_age_s": 180,
    "stop_c": 40.0, "resume_c": 39.0, "stop_pct": 20, "resume_pct": 21,
    "limit_s": 900,            # working time of one task; time at rest does not count
    "rest_limit_s": 14400,     # a task that must rest longer than this is ended
    "max_mb": 900,             # memory of the agent and everything it started
    "floor_mb": 350,           # and what the phone must still have free
    "subtasks": 1,             # sub-tasks at one time
    "grace_s": 8,              # from the polite stop to the hard one
    "memory_chars": 12000,
}


def base_dir(base=None):
    return os.path.abspath(base or os.environ.get("PHONE_AGENT_BASE") or os.path.join(os.path.expanduser("~"), "phone_agent"))


def load(base=None):
    """-> the settings with every default filled in; an unknown name is refused, so a slip of the pen is not a silent default"""
    base = base_dir(base)
    conf = dict(DEFAULTS)
    path = os.path.join(base, "config.json")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            own = json.load(fh)
        unknown = sorted(set(own) - set(DEFAULTS))
        if unknown:
            raise ValueError("config.json has names nobody reads: " + ", ".join(unknown))
        conf.update(own)
    conf["base"] = base
    return conf


def write_text(path, text):
    """whole or not at all: a reader never sees half a file"""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = "%s.%d.tmp" % (path, os.getpid())
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.replace(tmp, path)


def write_json(path, doc):
    write_text(path, json.dumps(doc, indent=1, sort_keys=True) + "\n")


def read_json(path, default=None):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return default
