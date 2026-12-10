#!/usr/bin/env python
"""phone_link.py - THE LAPTOP'S ROUTE TO THE PHONE: USB first, then Wi-Fi, else a one-line skip (engine_helper, 2026-11-14, row PHONE-LINK).
The admin pulled the USB cable by mistake (11-14 08:5xZ) and wants the laptop to reconnect by itself, or better to keep working over Wi-Fi.
Every laptop job that talks to the phone (tools/hlev_note.py, tools/phone_guard.py, the seat dispatcher tools/phone_dispatch.py, the relay
tools/phone_proxy.py) asks THIS for the route that works now:

    python tools/phone_link.py --probe        prints `usb`, or `wifi <addr>`, or `phone: not reachable (USB absent, Wi-Fi <addr> refused)`;
                                              exit 0 with a route, 3 with the skip line
    python tools/phone_link.py --json         the same as one JSON line
    python tools/phone_link.py --selftest

THE ORDER (the brief, plan-phone-link-brief.md; option B, no phone setting changes, the ssh key is ~/.ssh/id_ed25519):
  1. USB: `adb devices` shows a device in state `device` -> `adb forward tcp:8022 tcp:8022` is re-applied (a pulled cable loses it) and
     Termux's sshd must answer on localhost:8022 (its SSH banner is read: an adb forward accepts a connection even when nothing listens
     on the phone, so a connect alone proves nothing). While USB is up the phone's Wi-Fi address is learned (`adb shell ip -4 addr show
     wlan0`, no ssh needed) and saved to ~/B4L/tmp/phone_addr.json, again on every USB contact;
  2. Wi-Fi: Termux sshd on <saved address>:8022 answers its SSH banner -> `wifi <addr>`;
  3. else the skip line, and the job skips this round.
A forward that outlived its device (`adb forward --list` still names it, `adb devices` does not) is NOT usb. The saved address is only ever a
private IPv4 (10.x, 172.16-31.x, 192.168.x): a file with anything else (an ssh option smuggled in as a "host") is ignored.
ssh_argv() / scp_argv() build the command for the route found; the host key is pinned under one alias (HostKeyAlias=phone-s23), so the key
learned over USB is the one checked over Wi-Fi.
"""
import argparse
import ipaddress
import json
import math
import os
import re
import socket
import subprocess
import sys
import time

# NO-WINDOW (engine 11-15 05:4xZ, the cmd storm): phone_stack_keep starts this tool DETACHED (no console), so on Windows every
# console child it runs (adb, ssh) got a NEW console window, every few seconds while ssh to the phone failed: the admin could
# not type. Every child of this process now starts with CREATE_NO_WINDOW unless the caller sets creationflags itself.
if os.name == "nt":
    _NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
    _Popen_init = subprocess.Popen.__init__

    def _quiet_init(self, *a, **kw):
        if not kw.get("creationflags"):
            kw["creationflags"] = _NO_WINDOW
        _Popen_init(self, *a, **kw)

    subprocess.Popen.__init__ = _quiet_init

HOME = os.path.expanduser("~")
ADB = os.environ.get("ADB") or os.path.join(HOME, "AppData", "Local", "platform-tools", "adb.exe")
KEY = os.path.join(HOME, ".ssh", "id_ed25519")
PORT = 8022
ADDR_FILE = os.path.join(HOME, "B4L", "tmp", "phone_addr.json")
HOST_KEY_ALIAS = "phone-s23"


RFC1918 = [ipaddress.ip_network(n) for n in ('10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16')]   # the only LANs


def private_ipv4(s):
    """the address as a string when it is a private IPv4 (RFC 1918), else None: nothing else is ever used as an ssh host"""
    try:
        ip = ipaddress.ip_address(str(s).strip())
    except ValueError:
        return None
    # RFC1918-ONLY (forge 12-03, row t_26120314561445bcbd): ip.is_private also says True for 0.0.0.0/8, the TEST-NET
    # and benchmarking blocks (192.0.2/24, 198.18/15, 198.51.100/24, 203.0.113/24) and 240/4, so six families that are
    # not a LAN were accepted as an ssh host; the docstring and this file's own plant say 10.x, 172.16-31.x, 192.168.x.
    return str(ip) if ip.version == 4 and any(ip in n for n in RFC1918) else None


def banner(host, port=PORT, timeout=5.0):
    """True when something on host:port starts talking SSH (reads the banner, sends nothing)"""
    try:
        with socket.create_connection((host, port), timeout=timeout) as s:
            s.settimeout(timeout)
            return s.recv(8).startswith(b"SSH-")
    except OSError:
        return False


def adb(args, run=subprocess.run, timeout=30):
    try:
        r = run([ADB] + args, capture_output=True, timeout=timeout)
        return r.returncode, (r.stdout or b"").decode("utf-8", "replace")
    except FileNotFoundError as e:                     # AUDIT-FIX 7: a missing ADB is surfaced, never a silent (1, "")
        raise RuntimeError("phone_link: adb not found at %s" % ADB) from e
    except subprocess.TimeoutExpired:                  # AUDIT-FIX (t_261209064449e5449b #3): a timeout is not an adb exit 1 we invented;
        return -1, "adb timed out after %s s" % timeout   # callers test rc == 0, so -1 reads as failure with the reason kept in the text
    except Exception:
        return 1, ""


def adb_devices(run=subprocess.run):
    """[(serial, state)] from `adb devices` (the one adb call that names no device)"""
    rc, out = adb(["devices"], run)
    if rc != 0:
        return []
    rows = []
    for ln in out.splitlines()[1:]:                    # AUDIT-FIX 2: a state may hold a space ("no permissions")
        parts = ln.strip().split("\t")
        if len(parts) >= 2 and parts[0] and parts[1].strip():
            rows.append((parts[0], parts[1].strip()))
    return rows


def usb_devices(run=subprocess.run):
    """USB serials in state `device`: a serial WITHOUT ':' (the wireless one is ip:port; an offline or unauthorized one, or a stale forward, is not a device)"""
    return [sr for sr, st in adb_devices(run) if st == "device" and ":" not in sr]


def wireless_devices(run=subprocess.run):
    """wireless-debugging serials (ip:port) in state `device`"""
    return [sr for sr, st in adb_devices(run) if st == "device" and re.fullmatch(r"\d+\.\d+\.\d+\.\d+:\d+", sr)]


# PHONE-SERIAL (engine 11-19 00:0xZ, site measured 11-18 23:5xZ): route() took usb_devices()[0] as THE phone, and with the
# Honor (CLK-LX3, serial AM4U9X3C23G08471) on the cable it forwarded 8022 to the Honor, learn_addr() saved the Honor's address
# and serial as the S23's, every ssh then met the Honor's host key under HostKeyAlias=phone-s23 and failed, and the screen
# gate read the S23 as paused (0 of the last 70 screens on the phone). The phone is the S23 by its ro.serialno, never "the
# first device": only that serial is routed, learned or read; any other device on the cable or on the LAN is left alone.
PHONE_SERIAL = os.environ.get("B4L_PHONE_SERIAL") or "R5CW12D46TB"      # the S23 (SM-S918B); env overrides it for a new phone


def phone_usb(run=subprocess.run):
    """the S23's USB serial when its cable is in (state `device`), else None; another phone on USB is not it"""
    return PHONE_SERIAL if PHONE_SERIAL in usb_devices(run) else None


def pick_serial(run=subprocess.run):
    """the S23 adb calls name: its USB serial, else its wireless-debugging serial (ro.serialno checked), else None"""
    return phone_usb(run) or wireless_phone(run)


def adb_on(serial, args, run=subprocess.run, timeout=30):
    """one adb call on a named device"""
    return adb(["-s", serial] + list(args), run, timeout)


def read_saved(path=ADDR_FILE):
    try:
        return private_ipv4(json.load(open(path, encoding="utf-8")).get("addr"))
    except (OSError, ValueError, AttributeError, TypeError):   # AUDIT-FIX 1: a plain path value (None/123) is no address
        return None


def read_state(path=ADDR_FILE):
    try:
        d = json.load(open(path, encoding="utf-8"))
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def save_state(path, **kw):
    cur = read_state(path)
    cur.update({k: v for k, v in kw.items() if v is not None})
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(cur, f)
    os.replace(tmp, path)


def learn_addr(run=subprocess.run, path=ADDR_FILE, now=time.time, serial=None):
    """the phone's Wi-Fi address from the phone itself over adb (`adb -s <serial> shell`: no ssh needed); saved only when it reads as a private IPv4.
    The USB serial is saved too: it names the phone among the devices wireless debugging finds by mDNS."""
    serial = serial or pick_serial(run)
    if not serial or (":" not in serial and serial != PHONE_SERIAL):   # PHONE-SERIAL: another phone's address is never saved
        return None
    rc, out = adb_on(serial, ["shell", "ip -4 addr show wlan0"], run)
    m = re.search(r"inet (\d+\.\d+\.\d+\.\d+)", out) if rc == 0 else None
    addr = private_ipv4(m.group(1)) if m else None
    usb = serial if ":" not in serial else None
    if (addr and addr != read_saved(path)) or (usb and read_state(path).get("serial") != usb):
        save_state(path, addr=addr, port=PORT, serial=usb, at=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now())))
    return addr


def wireless_phone(run=subprocess.run, path=ADDR_FILE):
    """the wireless-debugging serial (ip:port) whose `getprop ro.serialno` is the saved USB serial, or None"""
    # AUDIT-FIX 10: read the saved USB serial from `path`; the pinned S23 is the fallback when nothing is saved
    want = str(read_state(path).get("serial") or PHONE_SERIAL)
    for sr in wireless_devices(run):
        rc, out = adb_on(sr, ["shell", "getprop ro.serialno"], run)
        if rc == 0 and out.strip() == want:
            return sr
    return None


MDNS_RX = re.compile(r"^(adb-(\S+?)-\S+)\s+_adb-tls-connect\._tcp\s+(\d+\.\d+\.\d+\.\d+):(\d+)\s*$")


def ensure_wireless(run=subprocess.run, path=ADDR_FILE):
    """wireless debugging's port changes at every phone restart and Wi-Fi toggle: when no ip:port device is connected, find the phone's current port with
    `adb mdns services` and `adb connect` to it. Only the PHONE: a service whose serial is the saved USB serial, or whose address is the saved Wi-Fi address,
    and only a private IPv4; any other device on the LAN is never connected. -> the serial connected now, or None
    AUDIT-M19 (forge 11-21, row t_261120155945b5ca23): the ALREADY-CONNECTED fast path returned `have[0]` - the first wireless device in state
    `device`, whatever it is - while every other path in this file checks the S23's own ro.serialno or its saved address. A connected stranger (the
    Honor, a TV, a box) was handed back as the phone, the same class of fault this file's header records for the USB side. The connected devices are
    checked the way the mdns candidates are (the saved address, else the saved USB serial read off the device), and one that is neither is left alone:
    the port search below still finds the phone if it is on the LAN with a moved port."""
    st = read_state(path)
    want_serial, want_addr = st.get("serial"), private_ipv4(st.get("addr"))
    if not (want_serial or want_addr):
        return None
    for sr in wireless_devices(run):
        # AUDIT-FIX (t_261209064449e5449b #4/#14): the saved address alone never names the phone when a saved serial
        # contradicts it - a stranger holding the reused IP is checked by its own ro.serialno, like every other path
        if want_addr and private_ipv4(str(sr).split(":")[0]) == want_addr and not want_serial:
            return sr
        if want_serial:
            rc, out = adb_on(sr, ["shell", "getprop ro.serialno"], run)
            if rc == 0 and str(out).strip() == want_serial:
                return sr
    rc, out = adb(["mdns", "services"], run)
    if rc != 0:
        return None
    for ln in out.splitlines():
        m = MDNS_RX.match(ln.strip())
        if not m:
            continue
        _name, ser, ip, port = m.groups()
        # AUDIT-FIX 9: a None serial must match nothing (None == None connected an unrelated private device)
        # AUDIT-FIX (t_261209064449e5449b #4/#14): a known-different serial rejects even at the saved address
        if not private_ipv4(ip) or (want_serial and ser and ser != want_serial) or not ((want_serial and ser == want_serial) or (want_addr and ip == want_addr)):
            continue
        rc2, _ = adb(["connect", "%s:%s" % (ip, port)], run)
        if rc2 == 0 and ("%s:%s" % (ip, port)) in wireless_devices(run):
            return "%s:%s" % (ip, port)
    return None


def route(run=subprocess.run, probe=banner, path=ADDR_FILE, now=time.time):
    """-> {"route": "usb"|"wifi"|None, "host", "port", "addr", "line"}; the one place that decides how this laptop reaches the phone now"""
    saved = read_saved(path)
    usb_note = "USB absent"
    # NO-ADB-ROUTE (engine 12-06): AUDIT-FIX 7 made a missing adb raise. Here it is "no USB" with its reason in the note, the
    # adb steps (wireless debugging) are skipped, and the saved address is still probed over SSH. It crashed fleet_offload's
    # local studies (local_study -> phone_study.route) on any machine without adb.
    no_adb = False
    try:
        others = usb_devices(run)
    except RuntimeError as e:
        others, no_adb, usb_note = [], True, "USB absent: %s" % e
    usb = [PHONE_SERIAL] if PHONE_SERIAL in others else []
    if others and not usb:
        usb_note = "USB holds another phone (%s), not the S23" % ", ".join(others)
    if usb:
        rc, _ = adb_on(usb[0], ["forward", "tcp:%d" % PORT, "tcp:%d" % PORT], run)       # re-applied on EVERY call (a pulled cable loses it), on the USB serial only
        learned = learn_addr(run, path, now, usb[0])
        saved = learned or saved
        if rc == 0 and probe("localhost", PORT):
            return {"route": "usb", "host": "localhost", "port": PORT, "addr": saved, "line": "usb"}
        usb_note = "USB present but Termux sshd does not answer"
    # AUDIT-FIX 3: a cable in but unusable still re-checks the phone by wireless; a stale saved address is never trusted
    # because USB was present. PHONE-SERIAL: the S23 itself over wireless debugging (ro.serialno checked) says its address.
    sr0 = None if no_adb else wireless_phone(run, path)
    if sr0:
        saved = learn_addr(run, path, now, sr0) or saved
    if saved and probe(saved, PORT):
        return {"route": "wifi", "host": saved, "port": PORT, "addr": saved, "line": "wifi %s" % saved}
    # WIFI-RELEARN (engine 11-17 11:2xZ, measured): the router gave the S23 a new address (.155 -> .128) while no cable was in,
    # and only the USB path relearned it, so hlev_note failed every hour on the stale one. A wireless-debugging serial whose
    # ro.serialno is the saved USB serial is the phone itself: read its address there (never another device on the LAN).
    sr = None if no_adb else wireless_phone(run, path)
    if sr:
        learned = learn_addr(run, path, now, sr)
        if learned and learned != saved and probe(learned, PORT):
            return {"route": "wifi", "host": learned, "port": PORT, "addr": learned, "line": "wifi %s" % learned}
    wifi =("Wi-Fi %s refused" % saved) if saved else "Wi-Fi address unknown"
    return {"route": None, "host": None, "port": None, "addr": saved, "line": "phone: not reachable (%s, %s)" % (usb_note, wifi)}


LOG = os.path.join(HOME, "B4L", "tmp", "phone_link.log")
STATE_LINE = os.path.join(HOME, "B4L", "tmp", "phone_link_last.json")


def keep(run=subprocess.run, probe=banner, path=ADDR_FILE, log=LOG, last=STATE_LINE, now=time.time):
    """THE KEEP-ALIVE PASS (a cc sched job every 5 min): find the wireless port again when it moved, re-apply the USB forward, ask route(), and write ONE line
    to the log only when the route CHANGED since the last pass. -> the route dict (with "wireless": the ip:port serial now connected, or None)"""
    # AUDIT-FIX (t_261209064449e5449b #11/#13/#16/#17): no adb binary at all - usb_devices raises (AUDIT-FIX 7);
    # route() below already falls back to probing the saved address, so skip the wireless re-find instead of crashing
    try:
        have_usb = usb_devices(run)
    except RuntimeError:
        have_usb = None
    wl = None if have_usb is None else (ensure_wireless(run, path) if have_usb or read_saved(path) else None)
    r = dict(route(run, probe, path, now), wireless=wl)
    prev = None
    try:
        prev = json.load(open(last, encoding="utf-8")).get("line")
    except (OSError, ValueError, AttributeError):
        pass
    if prev != r["line"]:
        os.makedirs(os.path.dirname(log), exist_ok=True)
        stamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now()))
        with open(log, "a", encoding="utf-8", newline="\n") as f:
            f.write("%s %s%s\n" % (stamp, r["line"], (" (wireless adb %s)" % wl) if wl else ""))
        tmp = last + ".tmp"
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            json.dump({"line": r["line"], "at": stamp}, f)
        os.replace(tmp, last)
    return r


def _opts(key=KEY):
    return ["-i", key, "-o", "IdentitiesOnly=yes", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15",
            # PHONE-SSH-ORPHAN: a frozen phone ends the session after 30 s, so a probe never outlives its killed parent
            "-o", "ServerAliveInterval=10", "-o", "ServerAliveCountMax=3",
            "-o", "HostKeyAlias=" + HOST_KEY_ALIAS, "-o", "StrictHostKeyChecking=accept-new"]


def dial_host(r):
    """the address ssh/scp dial: the USB forward listens on IPv4 only, and Windows' `localhost` tries ::1 first and is
    refused - "banner exchange: Connection to UNKNOWN port -1" while route()'s probe (127.0.0.1) says the phone is up."""
    h = str(r.get("host") or "")
    return "127.0.0.1" if h in ("", "localhost") else h   # AUDIT-FIX 4: a missing host dials loopback, never ""


def ssh_argv(r, remote_cmd, key=KEY):
    """the ssh command for the route r (a dict from route()); raises when there is no route, so a job never ssh-es to nothing.
    Keepalive (SSH-ORPHAN t_261208075925245011): a dead link ends ssh in ~30 s even when the calling job was killed
    and this ssh was orphaned; the -N relay tunnel keeps its own settings and does not take these."""
    if not r or not r.get("route"):
        raise RuntimeError((r.get("line") if r else "") or "phone: no route")   # AUDIT-FIX 5: no line key is no RuntimeError key
    if not r.get("port"):   # AUDIT-FIX (t_261209064449e5449b #2/#6/#7/#9): a route with no port is no route, never a KeyError
        raise RuntimeError((r.get("line") if r else "") or "phone: no port")
    # the pair precedes _opts: ssh takes the FIRST -o value (ssh -G, measured 12-09), so after _opts' 10/3 it would be inert
    return ["ssh", "-p", str(r["port"]), "-o", "ServerAliveInterval=15", "-o", "ServerAliveCountMax=2"] + _opts(key) + [dial_host(r), remote_cmd]


def scp_argv(r, remote_path, local_path, key=KEY):
    if not r or not r.get("route"):
        raise RuntimeError((r.get("line") if r else "") or "phone: no route")
    if not r.get("port"):   # AUDIT-FIX (t_261209064449e5449b #6/#7/#9): no port, no KeyError
        raise RuntimeError((r.get("line") if r else "") or "phone: no port")
    return ["scp", "-P", str(r["port"]), "-o", "ServerAliveInterval=15", "-o", "ServerAliveCountMax=2"] + _opts(key) + ["%s:%s" % (dial_host(r), remote_path), local_path]


RELAY_PORTS = (18083, 18084)      # the laptop's auth proxies (tools/phone_proxy.py): Go free models, OpenRouter zero-priced


def tunnel_argv(r, ports=RELAY_PORTS, key=KEY):
    """THE RELAY'S LINK: one `ssh -N -R` that carries the phone's 127.0.0.1:<port> back to the laptop's 127.0.0.1:<port> over the route in use (USB or Wi-Fi).
    The proxies listen on the laptop's loopback only, so no LAN address ever listens and no other address can reach them; the phone's seats keep
    baseURL http://127.0.0.1:<port>/v1 on either route. (`adb reverse` is USB-only; this one survives the cable.)"""
    if not r or not r.get("route"):
        raise RuntimeError((r.get("line") if r else "") or "phone: no route")
    if not r.get("port"):   # AUDIT-FIX (t_261209064449e5449b): same port guard as ssh/scp
        raise RuntimeError((r.get("line") if r else "") or "phone: no port")
    fwd = []
    for q in ports:
        fwd += ["-R", "127.0.0.1:%d:127.0.0.1:%d" % (q, q)]
    return (["ssh", "-N", "-p", str(r["port"])] + _opts(key) + ["-o", "ExitOnForwardFailure=yes", "-o", "ServerAliveInterval=15", "-o", "ServerAliveCountMax=3"]
            + fwd + [r["host"]])


def keep_tunnel(popen=subprocess.Popen, route_fn=None, sleep=time.sleep, stop=lambda: False, say=print, retry_s=10):
    """the relay's supervisor: while no stop, take the route that works now, hold the tunnel on it, and when the tunnel ends (the cable pulled, the Wi-Fi gone)
    ask for the route again: USB back -> usb, no cable -> wifi, nothing -> one skip line and a retry in retry_s seconds"""
    route_fn = route_fn or route
    try:                                                # AUDIT-FIX 6: a bad retry_s never crashes the supervisor
        # AUDIT-FIX (t_261209064449e5449b #1/#8/#10/#12/#15): keep fractions (2.5 stays 2.5); inf/nan/huge read as the default
        retry_s = 10 if retry_s is None else (max(1.0, v) if math.isfinite(v := float(retry_s)) else 10)
    except (TypeError, ValueError, OverflowError):
        retry_s = 10
    last = None
    wait = 1
    while not stop():
        r = route_fn()
        if not r["route"]:
            if r["line"] != last:
                say(r["line"])
            last = r["line"]
            sleep(retry_s)
            continue
        if r["line"] != last:
            say("relay tunnel over " + r["line"])
        last = r["line"]
        t0 = time.monotonic()
        p = popen(tunnel_argv(r))
        while p.poll() is None and not stop():
            sleep(5)
        if p.poll() is None:
            p.terminate()
            return
        held = time.monotonic() - t0
        # BACKOFF (11-15 cmd storm): a tunnel that dies at once (sshd down on the phone) doubled no wait and re-ran adb + ssh every
        # 2 s forever; now each fast death doubles the wait up to 300 s, and a tunnel that held 60 s resets it
        wait = 1 if held >= 60 else min(300, max(2, wait * 2))   # AUDIT-FIX 11: back to the initial 1 s, not 2
        say("relay tunnel ended (exit %s after %d s): asking for the route again in %d s" % (p.returncode, int(held), wait))
        last = None
        sleep(wait)


def selftest():
    import tempfile
    n = 0

    def ok(cond, what):
        nonlocal n
        assert cond, what
        n += 1
        print("ok  ", what)

    d = tempfile.mkdtemp(prefix="phonelink_")
    path = os.path.join(d, "phone_addr.json")
    state = {"devices": "List of devices attached\nR5CW12D46TB\tdevice\n", "ip": "    inet 192.168.50.88/24 brd 192.168.50.255 scope global wlan0\n", "calls": [],
             "mdns": "List of discovered mdns services\n", "connect_ok": True}
    FWD = ["-s", "R5CW12D46TB", "forward", "tcp:8022", "tcp:8022"]

    class R:
        def __init__(self, rc=0, out=""):
            self.returncode, self.stdout = rc, out.encode()

    def run(argv, capture_output=True, timeout=None):
        a = argv[1:]
        state["calls"].append(list(a))
        if a == ["devices"]:
            return R(0, state["devices"])
        if a == ["mdns", "services"]:
            return R(0, state["mdns"])
        if a[:1] == ["connect"]:
            if state["connect_ok"]:
                state["devices"] += "%s\tdevice\n" % a[1]
            return R(0 if state["connect_ok"] else 1, "connected to %s" % a[1])
        ndev = sum(1 for ln in state["devices"].splitlines()[1:] if ln.strip().endswith("device"))
        if a[:1] != ["-s"]:
            return R(1, "adb: more than one device/emulator" if ndev > 1 else "")        # an unnamed call with two devices fails, as the real adb does
        a = a[2:]
        if a[:1] == ["forward"]:
            return R(0, "8022")
        if a[:1] == ["shell"] and "getprop ro.serialno" in " ".join(a[1:]):
            return R(0, state.get("serialno", "R5CW12D46TB") + "\n")      # the wireless device answers as the S23 unless planted
        if a[:1] == ["shell"]:
            return R(0, state["ip"])
        return R(0, "")

    up = {"localhost": True, "192.168.50.88": True}
    probe = lambda h, p=PORT, timeout=5: up.get(h, False)

    r = route(run, probe, path)
    ok(r["route"] == "usb" and r["line"] == "usb" and r["host"] == "localhost", "USB present (device state, forward applied, sshd answers) gives usb")
    ok(FWD in state["calls"], "USB: adb forward is re-applied on the call, naming the USB serial (-s)")
    state["calls"].clear()
    route(run, probe, path)
    ok(state["calls"].count(FWD) == 1, "USB: and again on EVERY call (a pulled cable loses it)")
    ok(all(c[:1] == ["-s"] or c[:1] in (["devices"], ["mdns"], ["connect"]) for c in state["calls"]), "every adb call that targets a device names it with -s")
    ok(read_saved(path) == "192.168.50.88", "USB: the phone's Wi-Fi address is learned from the phone and saved")
    state["ip"] = "    inet 192.168.50.99/24 scope global wlan0\n"
    route(run, probe, path)
    ok(read_saved(path) == "192.168.50.99", "USB: the address is re-learned on each USB contact")
    state["ip"] = "garbage with no address\n"
    route(run, probe, path)
    ok(read_saved(path) == "192.168.50.99", "USB: an unreadable answer never clobbers the saved address")
    state["ip"] = "    inet 8.8.8.8/24 scope global wlan0\n"
    route(run, probe, path)
    ok(read_saved(path) == "192.168.50.99", "USB: a public address is never saved as the phone's")
    # PHONE-RUN (engine 73129): wireless debugging is on too, so adb sees TWO devices: the USB serial and ip:port
    state["devices"] = "List of devices attached\nR5CW12D46TB\tdevice\n192.168.50.99:40487\tdevice\n"
    state["ip"] = "    inet 192.168.50.99/24 scope global wlan0\n"
    state["calls"].clear()
    r = route(run, probe, path)
    ok(r["route"] == "usb" and FWD in state["calls"] and not any(c[:1] == ["forward"] for c in state["calls"]),
       "PLANT (red on the old code): two adb devices (USB + wireless): the forward is applied with -s on the USB serial, never unnamed (an unnamed one fails 'more than one device')")
    ok(usb_devices(run) == ["R5CW12D46TB"] and wireless_devices(run) == ["192.168.50.99:40487"] and pick_serial(run) == "R5CW12D46TB",
       "PLANT: an ip:port serial is never counted as USB; the call target is the USB serial while the cable is in")
    state["devices"] = "List of devices attached\n192.168.50.99:40487\tdevice\n"
    up.update({"localhost": True, "192.168.50.99": False})
    r = route(run, probe, path)
    ok(usb_devices(run) == [] and r["route"] != "usb" and pick_serial(run) == "192.168.50.99:40487",
       "PLANT: only the wireless device (cable out): not usb even when localhost:8022 still accepts; adb calls name the wireless serial")
    # PHONE-SERIAL (11-18 23:5xZ): the Honor on the cable is never the S23 - no forward to it, no address learned from it
    saved_before = read_saved(path)
    state["devices"] = "List of devices attached\nAM4U9X3C23G08471\tdevice\n"
    state["ip"] = "    inet 192.168.50.172/24 scope global wlan0\n"
    state["calls"].clear()
    up.update({"localhost": True})
    r = route(run, probe, path)
    ok(r["route"] != "usb" and not any(c[:2] == ["-s", "AM4U9X3C23G08471"] for c in state["calls"])
       and read_saved(path) == saved_before and "another phone" in r["line"] and pick_serial(run) is None,
       "PLANT (red on the old code): another phone on the cable is never routed, forwarded, read or learned as the S23")
    state["devices"] = "List of devices attached\n192.168.50.172:40001\tdevice\n"
    state["serialno"] = "AM4U9X3C23G08471"
    ok(pick_serial(run) is None and wireless_phone(run, path) is None,
       "PLANT: a wireless device whose ro.serialno is the Honor is not the S23")
    state.pop("serialno")
    state["ip"] = "    inet 192.168.50.99/24 scope global wlan0\n"
    # a changed wireless port is found again through `adb mdns services` and connected: only the PHONE (saved USB serial or saved address), only a private IPv4
    state["devices"] = "List of devices attached\nR5CW12D46TB\tdevice\n"
    route(run, probe, path)
    ok(read_state(path).get("serial") == "R5CW12D46TB", "USB contact saves the phone's USB serial beside its Wi-Fi address")
    state["devices"] = "List of devices attached\n"
    state["mdns"] = ("List of discovered mdns services\nadb-OTHERPHONE99-zzzz\t_adb-tls-connect._tcp\t192.168.50.77:41000\n"
                     "adb-R5CW12D46TB-bAnDPo\t_adb-tls-connect._tcp\t192.168.50.99:43211\n")      # the stranger is listed FIRST
    state["calls"].clear()
    got = ensure_wireless(run, path)
    ok(got == "192.168.50.99:43211" and ["connect", "192.168.50.99:43211"] in state["calls"] and ["connect", "192.168.50.77:41000"] not in state["calls"],
       "PLANT: the wireless port changed (40487 -> 43211): found through adb mdns services and connected; another phone on the LAN is never connected")
    state["devices"] = "List of devices attached\n"
    state["mdns"] = "List of discovered mdns services\nadb-R5CW12D46TB-x\t_adb-tls-connect._tcp\t8.8.8.8:40000\n"
    state["calls"].clear()
    ok(ensure_wireless(run, path) is None and not any(c[:1] == ["connect"] for c in state["calls"]), "a service on a public address is never connected, even with the phone's serial")
    state["devices"] = "List of devices attached\n192.168.50.99:43211\tdevice\n"
    state["calls"].clear()
    ok(ensure_wireless(run, path) == "192.168.50.99:43211" and not any(c[:1] in (["mdns"], ["connect"]) for c in state["calls"]), "a wireless device already connected: no mdns call, no new connect")
    state["devices"] = "List of devices attached\n"
    state["mdns"] = "List of discovered mdns services\nadb-R5CW12D46TB-bAnDPo\t_adb-tls-connect._tcp\t192.168.50.99:43211\n"
    state["connect_ok"] = False
    ok(ensure_wireless(run, path) is None, "a connect that fails is no connection")
    state["connect_ok"] = True
    ok(ensure_wireless(run, os.path.join(d, "never_saved.json")) is None, "no saved serial or address: nothing is connected (the phone is unknown)")
    # the keep-alive pass: one line only when the route CHANGES
    klog, klast = os.path.join(d, "phone_link.log"), os.path.join(d, "last.json")
    state["devices"] = "List of devices attached\nR5CW12D46TB\tdevice\n"
    up.update({"localhost": True, "192.168.50.99": True})
    state["mdns"] = "List of discovered mdns services"+chr(10)          # the keep pass finds no second device here
    T0 = [1_800_000_000.0]
    keep(run, probe, path, klog, klast, lambda: T0[0])
    keep(run, probe, path, klog, klast, lambda: T0[0] + 300)
    lines = open(klog, encoding="utf-8").read().splitlines()
    ok(len(lines) == 1 and lines[0].endswith(" usb"), "keep: two passes on the same route write ONE log line")
    state["devices"] = "List of devices attached\n"
    up.update({"localhost": False, "192.168.50.99": True})
    state["mdns"] = "List of discovered mdns services\n"
    r = keep(run, probe, path, klog, klast, lambda: T0[0] + 600)
    lines = open(klog, encoding="utf-8").read().splitlines()
    ok(len(lines) == 2 and "wifi 192.168.50.99" in lines[1] and r["route"] == "wifi", "keep: the cable pulled is ONE more line, 'wifi <addr>'")
    state["devices"] = "List of devices attached\nR5CW12D46TB\tdevice\n"
    up["localhost"] = True
    keep(run, probe, path, klog, klast, lambda: T0[0] + 900)
    lines = open(klog, encoding="utf-8").read().splitlines()
    ok(len(lines) == 3 and lines[2].endswith(" usb"), "keep: the cable back is one more line, 'usb'")
    # the cable out
    state["devices"] = "List of devices attached\n"
    up.update({"localhost": False, "192.168.50.99": True})
    r = route(run, probe, path)
    ok(r["route"] == "wifi" and r["line"] == "wifi 192.168.50.99" and r["host"] == "192.168.50.99", "USB absent plus a saved address that answers gives wifi <addr>")
    up["192.168.50.99"] = False
    r = route(run, probe, path)
    ok(r["route"] is None and r["line"] == "phone: not reachable (USB absent, Wi-Fi 192.168.50.99 refused)", "both absent gives the one-line skip, naming the refused address")
    r0 = route(run, probe, os.path.join(d, "none.json"))
    ok(r0["route"] is None and r0["line"] == "phone: not reachable (USB absent, Wi-Fi address unknown)", "no saved address: the skip line says the address is unknown")
    # a stale forward: the device is gone, the laptop's forwarded port still accepts (adb keeps the listener) - must NOT report usb
    up.update({"localhost": True, "192.168.50.99": False})
    r = route(run, probe, path)
    ok(r["route"] is None and "usb" not in r["line"].split()[0], "PLANT (red): a stale forward (device gone, localhost:8022 still accepts) is not usb")
    for dev in ("List of devices attached\nR5CW12D46TB\toffline\n", "List of devices attached\nR5CW12D46TB\tunauthorized\n"):
        state["devices"] = dev
        ok(route(run, probe, path)["route"] != "usb", "a device that is %s is not usb" % dev.split()[-1])
    # USB present but Termux's sshd down: the forward accepts, no banner: fall to Wi-Fi, say why
    state["devices"] = "List of devices attached\nR5CW12D46TB\tdevice\n"
    state["ip"] = "    inet 192.168.50.99/24 scope global wlan0\n"
    up.update({"localhost": False, "192.168.50.99": False})
    r = route(run, probe, path)
    ok(r["route"] is None and "USB present but Termux sshd does not answer" in r["line"], "USB present but sshd down: not usb (a connect alone proves nothing), and the line says so")
    up["192.168.50.99"] = True
    ok(route(run, probe, path)["route"] == "wifi", "USB present but sshd down on localhost only: wifi when the Wi-Fi address answers")
    # the saved file is data, never an ssh option
    for bad in ("-oProxyCommand=calc", "evil.example.com", "127.0.0.1", "169.254.1.1", "8.8.8.8", "192.168.50.99; rm -rf", ""):
        json.dump({"addr": bad}, open(path, "w"))
        assert read_saved(path) is None, bad
    ok(True, "saved address: an ssh option, a hostname, a loopback, a public or a malformed value is ignored (only private IPv4)")
    json.dump({"addr": "192.168.50.99"}, open(path, "w"))
    wr = {"route": "wifi", "host": "192.168.50.99", "port": 8022, "addr": "192.168.50.99", "line": "wifi 192.168.50.99"}
    a = ssh_argv(wr, "echo hi")
    ok(a[0] == "ssh" and a[a.index("-p") + 1] == "8022" and "BatchMode=yes" in a and "IdentitiesOnly=yes" in a and "HostKeyAlias=phone-s23" in a and a[-2] == "192.168.50.99" and a[-1] == "echo hi",
       "ssh_argv: key auth only, the host key pinned under one alias for USB and Wi-Fi, the route's host and port")
    ok(scp_argv(wr, "/r/f", "/l/f")[-2:] == ["192.168.50.99:/r/f", "/l/f"] and scp_argv(wr, "/r/f", "/l/f")[1] == "-P", "scp_argv: the same route")
    _usb = {"route": "usb", "host": "localhost", "port": 8022, "addr": "192.168.50.99", "line": "usb"}
    ok(dial_host(_usb) == "127.0.0.1" and ssh_argv(_usb, "true")[-2] == "127.0.0.1"
       and scp_argv(_usb, "/r/f", "/l/f")[-2] == "127.0.0.1:/r/f",
       "USB: ssh/scp dial 127.0.0.1, not 'localhost' (Windows tries ::1 first and the adb forward is IPv4 only) - the measured refusal")
    try:
        ssh_argv({"route": None, "line": "phone: not reachable (x)"}, "echo")
        raised = False
    except RuntimeError as e:
        raised = "not reachable" in str(e)
    ok(raised, "ssh_argv with no route raises (a job never ssh-es to nothing)")
    ok(private_ipv4("192.168.50.117") and private_ipv4("10.0.0.5") and private_ipv4("172.20.1.1") and not private_ipv4("172.32.0.1") and not private_ipv4("::1") and not private_ipv4("fe80::1"),
       "private_ipv4: 10.x, 172.16-31.x and 192.168.x only")
    ok(not any(private_ipv4(a) for a in ("192.0.2.1", "198.18.0.5", "198.51.100.7", "203.0.113.9", "0.0.0.0", "240.0.0.1")),
       "RFC1918-ONLY: the other families ip.is_private also calls private are no ssh host")
    # the relay's link: ssh -N -R on the route in use; loopback on both ends; the supervisor re-routes when the cable goes
    t = tunnel_argv(usb := {"route": "usb", "host": "localhost", "port": 8022, "addr": "192.168.50.99", "line": "usb"})
    ok(t[:2] == ["ssh", "-N"] and t[-1] == "localhost" and "ExitOnForwardFailure=yes" in t and t.count("-R") == 2
       and "127.0.0.1:18083:127.0.0.1:18083" in t and "127.0.0.1:18084:127.0.0.1:18084" in t and not any("0.0.0.0" in a or a.startswith("*:") for a in t),
       "tunnel_argv: ssh -N with one -R a port, both ends on LOOPBACK (the phone's 127.0.0.1 back to the laptop's 127.0.0.1): no LAN address ever listens")
    ok(tunnel_argv(wr)[-1] == "192.168.50.99" and tunnel_argv(wr)[tunnel_argv(wr).index("-p") + 1] == "8022", "tunnel_argv: the same tunnel over the Wi-Fi route")
    try:
        tunnel_argv({"route": None, "line": "phone: not reachable (x)"})
        raised = False
    except RuntimeError:
        raised = True
    ok(raised, "tunnel_argv with no route raises")
    seq = [usb, {"route": None, "line": "phone: not reachable (USB absent, Wi-Fi 192.168.50.99 refused)"}, wr]
    said, spawned, clock = [], [], {"i": 0, "stop": False}

    class FakeProc:
        def __init__(self, argv):
            spawned.append(argv)
            self.returncode, self.polls = 255, 0

        def poll(self):
            self.polls += 1
            return None if self.polls < 2 else 255          # the tunnel runs one poll, then its link drops

        def terminate(self):
            pass

    def fake_route():
        i = min(clock["i"], len(seq) - 1)
        clock["i"] += 1
        if clock["i"] > 5:
            clock["stop"] = True
        return seq[i]
    keep_tunnel(FakeProc, fake_route, sleep=lambda s_: None, stop=lambda: clock["stop"], say=said.append)
    ok(spawned[0][-1] == "localhost" and spawned[1][-1] == "192.168.50.99" and any("not reachable" in x for x in said) and any("over wifi 192.168.50.99" in x for x in said),
       "keep_tunnel: usb first; the tunnel drops, no route says one skip line, then the tunnel comes back over wifi by itself")
    # NO-WINDOW plant: on Windows a child started with no flags gets CREATE_NO_WINDOW
    if os.name == "nt":
        cp = subprocess.Popen([sys.executable, "-c", "pass"])
        cp.wait()
        ok(subprocess.Popen.__init__.__name__ == "_quiet_init", "NO-WINDOW: every child of phone_link starts with CREATE_NO_WINDOW (no console window per adb/ssh)")
    # BACKOFF plant: an ssh that dies at once is started at most 7 times in 600 fake seconds (red without the backoff: ~280)
    clock = {"t": 0.0, "starts": 0}
    real_mono = time.monotonic
    time.monotonic = lambda: clock["t"]
    try:
        class _Dead:
            returncode = 255
            def poll(self):
                return 255
        def _pop(argv):
            clock["starts"] += 1
            return _Dead()
        def _sl(sec):
            clock["t"] += sec
        keep_tunnel(popen=_pop, route_fn=lambda: {"route": "usb", "line": "usb", "host": "localhost", "port": 8022}, sleep=_sl,
                    stop=lambda: clock["t"] >= 600, say=lambda *_: None)
    finally:
        time.monotonic = real_mono
    ok(clock["starts"] <= 9, "BACKOFF: an ssh that dies at once is retried at most 9 times in 10 min (was every 2 s), got %d" % clock["starts"])
    # --- plants for the FREE-MUTATE survivor (orion, M2 :56): banner() itself, which the probe dict above never reaches ---
    class _Sock:
        def __init__(self, data=b"", refuse=False):
            self.data, self.refuse = data, refuse

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

        def settimeout(self, t):
            pass

        def recv(self, n):
            if self.refuse:
                raise OSError("Connection refused")
            return self.data[:n]

    class _SockMod:
        def __init__(self, sock=None, refuse=False):
            self.sock, self.refuse = sock, refuse

        def create_connection(self, *a, **k):
            if self.refuse:
                raise OSError("Connection refused")
            return self.sock

    _real_socket = socket
    try:
        globals()["socket"] = _SockMod(_Sock(b"SSH-2.0-OpenSSH_9.6"))
        ok(banner("192.168.50.88", PORT) is True, "banner: a host whose first bytes are an SSH banner is True (route()'s probe)")
        globals()["socket"] = _SockMod(_Sock(b"HTTP/1.1 400 Bad Request"))
        ok(banner("192.168.50.88", PORT) is False, "banner: a port answering something that is not SSH (HTTP) is False")
        globals()["socket"] = _SockMod(None, refuse=True)
        ok(banner("192.168.50.88", PORT) is False, "banner: a refused port is False, never an exception")
    finally:
        globals()["socket"] = _real_socket
    # --- plants for a fresh measure (forge 11-17): the address's trim, a list in the file, a None over a saved value,
    # a failed shell, a stranger phone's serial, only an address saved, and a tunnel that held exactly 60 s ---
    ok(private_ipv4(" 192.168.50.117\n") == "192.168.50.117",
       "PLANT: an address with whitespace around it is still read (private_ipv4 trims it)")
    _listf = os.path.join(d, "list.json")
    json.dump(["192.168.50.99"], open(_listf, "w"))
    ok(read_saved(_listf) is None, "PLANT: a file that holds a JSON LIST, not an object, reads no address (never an exception)")
    _kv = os.path.join(d, "kv.json")
    save_state(_kv, addr="192.168.50.99", port=8022)
    save_state(_kv, addr=None)
    ok(read_saved(_kv) == "192.168.50.99" and read_state(_kv).get("port") == 8022,
       "PLANT: save_state never writes a None over a saved value (only what it is given)")
    def _bad_shell(argv, capture_output=True, timeout=None):
        a = argv[1:]
        if a[:1] == ["-s"]:
            a = a[2:]                                              # the planted call names the device: look at what adb is asked
        if a == ["devices"]:
            return R(0, "List of devices attached\nR5CW12D46TB\tdevice\n")
        if a[:1] == ["forward"]:
            return R(0, "8022")
        if a[:1] == ["shell"]:
            return R(1, "    inet 192.168.50.55/24 brd 192.168.50.255 scope global wlan0\n")     # a FAILED read that still names an address
        return R(1, "")
    _p4 = os.path.join(d, "bad_shell.json")
    ok(learn_addr(_bad_shell, _p4, lambda: 1_800_000_000.0, serial="R5CW12D46TB") is None and read_saved(_p4) is None,
       "PLANT: a FAILED adb shell (rc 1) learns no address, even when its output names one")
    json.dump({"addr": "192.168.50.99", "serial": "R5CW12D46TB"}, open(path, "w"))
    state["devices"] = "List of devices attached\n192.168.50.99:40487\tdevice\n"
    state["serialno"] = "ZZ_STRANGER_SERIAL"
    ok(wireless_phone(run, path) is None,
       "PLANT: a wireless device whose ro.serialno is ANOTHER phone is not the phone (no route through a stranger)")
    state.pop("serialno")
    def _prop(argv, capture_output=True, timeout=None):
        if argv[1:] == ["devices"]:
            return R(0, "List of devices attached\n192.168.50.99:40487\tdevice\n")
        return R(0, "R5CW12D46TB\n")
    ok(wireless_phone(_prop, path) == "192.168.50.99:40487",
       "PLANT: the same read with the saved serial answers the device (the match, not the first wireless device)")
    json.dump({"addr": "192.168.50.99"}, open(path, "w"))          # the ADDRESS only: no USB serial was ever saved
    state["devices"] = "List of devices attached\n"
    state["mdns"] = "List of discovered mdns services\nadb-R5CW12D46TB-bAnDPo\t_adb-tls-connect._tcp\t192.168.50.99:43211\n"
    ok(ensure_wireless(run, path) == "192.168.50.99:43211",
       "PLANT: only the saved ADDRESS (no USB serial) is enough to find the moved wireless port")
    json.dump({"addr": "192.168.50.99", "serial": "R5CW12D46TB"}, open(path, "w"))
    state["mdns"] = "List of discovered mdns services\n"
    _said2, _clk = [], {"t": 0.0}
    _polls = [2, 13]                                                 # a tunnel dying at once, then one that held exactly 60 s
    class _Proc2:
        def __init__(self, polls):
            self.polls, self.need, self.returncode = 0, polls, 255
        def poll(self):
            self.polls += 1
            return None if self.polls < self.need else 255
        def terminate(self):
            pass
    def _pop2(argv):
        return _Proc2(_polls.pop(0) if _polls else 10 ** 6)
    _real_mono2 = time.monotonic
    time.monotonic = lambda: _clk["t"]
    try:
        keep_tunnel(popen=_pop2, route_fn=lambda: {"route": "usb", "line": "usb", "host": "localhost", "port": 8022},
                    sleep=lambda s: _clk.__setitem__("t", _clk["t"] + s), stop=lambda: _clk["t"] >= 200, say=_said2.append)
    finally:
        time.monotonic = _real_mono2
    _waits = [int(l.split(" again in ")[-1].split(" ")[0]) for l in _said2 if "again in" in l]
    ok("after 5 s" in " ".join(_said2) and "after 60 s" in " ".join(_said2) and _waits == [2, 1],
       "PLANT: a tunnel that held exactly 60 s RESETS the wait to 1 s (a 5 s death backs off to 2 s, the 60 s one goes back to the initial 1): %s" % _waits)
    print("PHONE_LINK SELFTEST: %d of %d" % (n, n))
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--probe", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--keep", action="store_true", help="the 5-minute keep-alive pass: re-find wireless debugging's port, re-apply the USB forward, log a change of route")
    ap.add_argument("--tunnel", action="store_true", help="hold the relay tunnel (the laptop's proxies to the phone's loopback) over whichever route works; until stopped")
    a = ap.parse_args()
    if a.tunnel:
        keep_tunnel()
        return 0
    if a.keep:
        r = keep()
        print(r["line"])
        return 0 if r["route"] else 3
    if a.selftest:
        return selftest()
    r = route()
    print(json.dumps(r) if a.json else r["line"])
    return 0 if r["route"] else 3


if __name__ == "__main__":
    sys.exit(main())
