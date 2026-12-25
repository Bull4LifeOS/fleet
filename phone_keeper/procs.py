"""The processes of one task, found by a mark in their environment.

The agent program starts each shell in a process group of its own, so a signal to the agent's group would miss them, and a
child whose parent died is nobody's child. The mark PHONE_AGENT_RUN=<id> is inherited by all of them, whoever they hang on."""
import os
import signal
import time

MARK = "PHONE_AGENT_RUN"


def _pids():
    return [int(d) for d in os.listdir("/proc") if d.isdigit()]


def marks():
    """-> {pid: run id} of every process of ours that carries the mark (a zombie has no environment and is not listed)"""
    want, out = (MARK + "=").encode(), {}
    for pid in _pids():
        if pid == os.getpid():
            continue
        try:
            with open("/proc/%d/environ" % pid, "rb") as fh:
                for part in fh.read().split(b"\0"):
                    if part.startswith(want):
                        out[pid] = part[len(want):].decode("utf-8", "replace")
                        break
        except OSError:
            continue
    return out


def members(run_id):
    return sorted(p for p, r in marks().items() if r == run_id)


def send(pids, sig):
    for pid in pids:
        try:
            os.kill(pid, sig)
        except (ProcessLookupError, PermissionError):
            pass


def memory_mb(pids):
    """what the processes really take: the proportional share (Pss) where the kernel tells it, else the resident size"""
    kb = 0
    for pid in pids:
        got = None
        for name, key in (("smaps_rollup", "Pss:"), ("status", "VmRSS:")):
            try:
                with open("/proc/%d/%s" % (pid, name), encoding="utf-8") as fh:
                    got = next((int(ln.split()[1]) for ln in fh if ln.startswith(key)), None)
            except OSError:
                got = None
            if got is not None:
                break
        kb += got or 0
    return kb / 1024.0


def free_mb():
    try:
        with open("/proc/meminfo", encoding="utf-8") as fh:
            return next(int(ln.split()[1]) for ln in fh if ln.startswith("MemAvailable:")) / 1024.0
    except (OSError, StopIteration):
        return None


def stop_all(run_id, grace_s, sleep=time.sleep):
    """a clean end: woken if frozen, asked to stop, then made to. -> how many had to be made to"""
    pids = members(run_id)
    send(pids, signal.SIGTERM)
    send(pids, signal.SIGCONT)
    end = time.monotonic() + grace_s
    while members(run_id) and time.monotonic() < end:
        sleep(0.2)
    hard = members(run_id)
    for _ in range(5):                     # a process may start another in the very moment the list is read
        left = members(run_id)
        if not left:
            break
        send(left, signal.SIGKILL)
        sleep(0.1)
    return len(hard)
