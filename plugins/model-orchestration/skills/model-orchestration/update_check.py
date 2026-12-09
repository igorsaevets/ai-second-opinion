#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Update check for the model-orchestration skill: is a newer release out? It only reports.

    python update_check.py                  # the daily check (respects the stamp); prints a notice when due
    python update_check.py --check -v       # the same, printing every outcome
    python update_check.py --status         # one VERDICT: is this install the newest release?
    python update_check.py --snooze         # quiet for DEFAULT_SNOOZE_DAYS days
    python update_check.py --show-what-would-be-sent

At most once a day it asks GitHub's tags API for the newest release tag (one GET, ETag-cached) and
compares it with VERSION. Its stamp - the only file it writes - lives outside the skill folder.
orchestrate.py calls pending_notice() at the end of a real round and prints what it returns.

What it never does (R204 I-8, 2026-12-09): download a release, run code it fetched, or write a
settings file - Claude Code's or any other tool's. Updating is the user's step: /plugin for a plugin
install, the installer (install.ps1 / install.sh, which run upgrade.py and keep the user's
settings) for a script install, `git pull` for a checkout. `--hook` stays as a no-op for the
session-start entry older script installs added to Claude Code's settings; INSTALL.md says how to
delete that entry by hand.

Kill switches: the variables named by DISABLE_ENV, NO_UPDATE_NOTIFIER_ENV and CI_ENV below.
"""

import argparse
import datetime
import json
import os
import ssl
import sys
import tempfile
import urllib.error
import urllib.request

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))

# Registry. Overrideable by env var so a fork rebuilds without editing this file.
GITHUB_OWNER = os.environ.get("MODEL_ORCH_UPDATE_OWNER", "igorsaevets")
GITHUB_REPO = os.environ.get("MODEL_ORCH_UPDATE_REPO", "ai-second-opinion")
# /tags rather than /releases/latest: measured 2026-08-20, this repo's Releases stop at
# v1.27.0 while tags continue to v1.33.1. Tags is authoritative.
# per_page=100 (R74; agy36flash, R73): this repo already carries more than 30 tags, and the
# GitHub /tags ordering is not semver - relying on the newest landing in an unsorted first 30
# is a drift trap. 100 is the API maximum; real pagination is not worth a stdlib page-walker
# for a repo that gains ~1 tag a day.
GITHUB_TAGS_URL = "https://api.github.com/repos/%s/%s/tags?per_page=100" % (
    GITHUB_OWNER, GITHUB_REPO)

# Where the skill lives inside the repository (the plugin's skill folder).
SKILL_SUBTREE = "plugins/model-orchestration/skills/model-orchestration"
# Every release ships these: update clients of kits up to 1.129.x refuse a release without any of them.
REQUIRED_SHIPPED_FILES = ("VERSION", "SKILL.md", "orchestrate.py", "routing.py",
                          "channels.json", "doctor.py", "upgrade.py", "update_check.py")
MAX_API_BYTES = 4 * 1024 * 1024

# Stamp OUTSIDE the plugin tree — an upgrade must not lose the snooze. The env override is
# for tests and for probing an install from another home without touching this one's stamp.
STAMP_PATH = os.environ.get("MODEL_ORCH_UPDATE_STAMP") or os.path.join(
    os.path.expanduser("~"), ".claude", "model-orchestration.update-check.json")

# Env vars we honour.
DISABLE_ENV = "MODEL_ORCH_UPDATE_CHECK"           # set to 0/no/off/false
NO_UPDATE_NOTIFIER_ENV = "NO_UPDATE_NOTIFIER"     # ecosystem convention (npm, gh, others)
CI_ENV = "CI"                                     # every CI system sets this to a truthy value
INTERVAL_HOURS_ENV = "MODEL_ORCH_UPDATE_CHECK_INTERVAL_HOURS"

# Daily. SUPERSEDED R136 (2026-10-03): «weekly, matched to the release cadence (~1/week)» was
# written when releases were weekly; by October 3-4 releases shipped per DAY, and a check made an
# hour before a release stayed silent for up to 7 days. One conditional GET per day is still
# nothing next to the release traffic it announces.
DEFAULT_INTERVAL_HOURS = 24
DEFAULT_SNOOZE_DAYS = 7
NETWORK_TIMEOUT_SECONDS = 3.0
API_TIMEOUT_SECONDS = 10.0          # --status is interactive; a slow answer beats a wrong "no net"

# Exponential backoff on network failure: 1h, 2h, 4h, 8h, 16h, capped at INTERVAL. On a truly
# offline machine every session pays the timeout budget with no benefit (panel: SPARK12CONT).
BACKOFF_HOURS = [1, 2, 4, 8, 16]

BANNER_HEAD = "[ai-second-opinion]"


class NetError(Exception):
    """Any failure of an outbound request. Callers decide whether it is silent."""


def _now_utc():
    return datetime.datetime.now(datetime.timezone.utc)


def _iso_now():
    return _now_utc().strftime("%Y-%m-%dT%H:%M:%SZ")


def _parse_iso(s):
    try:
        return datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(
            tzinfo=datetime.timezone.utc)
    except (ValueError, TypeError):
        return None


def _is_truthy(s):
    return (s or "").strip().lower() in ("1", "true", "yes", "on")


def _is_falsy(s):
    return (s or "").strip().lower() in ("0", "false", "no", "off")


def is_check_disabled():
    if _is_falsy(os.environ.get(DISABLE_ENV)):
        return True
    if os.environ.get(NO_UPDATE_NOTIFIER_ENV):
        return True
    if _is_truthy(os.environ.get(CI_ENV)):
        return True
    return False


def interval_seconds():
    v = os.environ.get(INTERVAL_HOURS_ENV)
    try:
        h = max(1, int(v))
        return h * 3600
    except (TypeError, ValueError):
        return DEFAULT_INTERVAL_HOURS * 3600


def read_local_version():
    """Installed version, from the VERSION file next to this script, or None."""
    p = os.path.join(HERE, "VERSION")
    try:
        with open(p, encoding="utf-8") as f:
            v = f.read().strip()
        return v or None
    except OSError:
        return None


def _changelog_section(text, version, max_lines=15, max_chars=2500):
    """The CHANGELOG section for `version` out of `text`: the lines after its "## X.Y.Z" header
    up to the next header, capped at `max_lines` non-blank lines. "" if not found."""
    v = (version or "").lstrip("vV").strip()
    if not v or not text:
        return ""
    # Header shapes that exist in this file: "## 1.34.0 — YYYY-MM-DD" and "## [1.3.1] — ...".
    out, capturing = [], False
    for ln in text.splitlines():
        if ln.startswith("## "):
            if capturing:
                break
            head = ln[3:].strip().lstrip("[").replace("]", " ", 1)
            if head.startswith(v + " ") or head.strip() == v:
                capturing = True
                out.append(ln)
                continue
        elif capturing:
            out.append(ln)
    if not out:
        return ""
    # Cap: enough to say what changed and stay well under Claude Code's 10 KB systemMessage
    # limit (panel: SPARK12CONT quoted the cap).
    take, kept, size = [], 0, 0
    for ln in out[1:]:  # skip the "## X.Y.Z" header itself
        take.append(ln)
        size += len(ln) + 1
        if ln.strip():
            kept += 1
        if kept >= max_lines or size >= max_chars:
            break
    return "\n".join(take).strip("\n")


def read_local_changelog_section(latest_version):
    """CHANGELOG section for `latest_version` from the copy shipped INSIDE the skill folder
    (package.py puts a trimmed CHANGELOG.md there: the newest releases, always the one it built - R154 И-9).
    "" if not found. Best-effort — no throws."""
    p = os.path.join(HERE, "CHANGELOG.md")
    try:
        with open(p, encoding="utf-8") as f:
            text = f.read()
    except OSError:
        return ""
    return _changelog_section(text, latest_version)


def read_stamp():
    try:
        with open(STAMP_PATH, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def write_stamp(stamp):
    """Atomic write via os.replace(). Same-dir tempfile is required for atomicity on Windows.
    Panel (all channels): concurrent session starts race on this file."""
    try:
        d = os.path.dirname(STAMP_PATH)
        os.makedirs(d, exist_ok=True)
        fd, tmp = tempfile.mkstemp(prefix=".update-check.", suffix=".json", dir=d)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump(stamp, f, indent=2, ensure_ascii=False)
                f.write("\n")
            os.replace(tmp, STAMP_PATH)
        except Exception:
            try:
                os.unlink(tmp)
            except OSError:
                pass
            raise
    except OSError:
        pass  # never fail on inability to write


def _backoff_seconds(consecutive_failures):
    """Exponential backoff so an air-gapped machine does not eat 3s every session."""
    idx = max(0, min(consecutive_failures - 1, len(BACKOFF_HOURS) - 1))
    return BACKOFF_HOURS[idx] * 3600


def stamp_is_fresh(stamp, now=None):
    now = now or _now_utc()
    last = _parse_iso((stamp or {}).get("last_check_utc"))
    if not last:
        return False
    # Clock skew: last_check in the future ⇒ system clock jumped back; treat as stale, do not
    # wait for it. (Panel: SPARK12CONT.)
    if last > now:
        return False
    fail_count = int((stamp or {}).get("consecutive_failures") or 0)
    window = _backoff_seconds(fail_count) if fail_count else interval_seconds()
    return (now - last).total_seconds() < window


def snooze_active(stamp, now=None):
    now = now or _now_utc()
    until = _parse_iso((stamp or {}).get("snoozed_until_utc"))
    if not until:
        return False
    if until < now - datetime.timedelta(days=365):
        # A snooze that expired a year ago is a lost stamp; ignore.
        return False
    return now < until


def _ver_tuple(s):
    """(1, 33, 1) from '1.33.1' or 'v1.33.1'; None for non-plain-release strings."""
    s = (s or "").lstrip("vV").strip()
    parts = s.split(".")
    if len(parts) < 2 or not all(p.isdigit() for p in parts):
        return None
    return tuple(int(p) for p in parts)


def is_newer(remote, local):
    """True if remote > local (numeric tuple compare, so 1.10.0 > 1.9.0). Equal ⇒ NOT newer."""
    rt, lt = _ver_tuple(remote), _ver_tuple(local)
    if rt is None or lt is None:
        return False
    return rt > lt


def _user_agent():
    """No installed version in the UA. With a small user base, version+IP+time is a
    fingerprint. Panel: 4 of 6 said drop. Adoption telemetry can be added opt-in later."""
    return "ai-second-opinion-update-check"


# ------------------------------------------------------------------- network

def _http_get(url, headers=None, timeout=NETWORK_TIMEOUT_SECONDS, dest=None, max_bytes=None):
    """The ONE outbound choke point. Returns (status, lower-cased headers, body) — body is bytes,
    or the byte count written when `dest` is a path (the archive is streamed, never held in
    memory). A 304 comes back as (304, headers, b""). Everything else that goes wrong raises
    NetError; callers decide whether that is silent (the daily check) or printed (--status)."""
    h = {"User-Agent": _user_agent()}
    h.update(headers or {})
    req = urllib.request.Request(url, headers=h)
    try:
        ctx = ssl.create_default_context()
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            status = getattr(resp, "status", None) or resp.getcode()
            hdrs = {k.lower(): v for k, v in resp.headers.items()}
            if dest is None:
                body = resp.read((max_bytes + 1) if max_bytes else -1)
                if max_bytes and len(body) > max_bytes:
                    raise NetError("response larger than %d bytes: %s" % (max_bytes, url))
                return status, hdrs, body
            total = 0
            with open(dest, "wb") as f:
                while True:
                    chunk = resp.read(65536)
                    if not chunk:
                        break
                    total += len(chunk)
                    if max_bytes and total > max_bytes:
                        raise NetError("download larger than %d bytes: %s" % (max_bytes, url))
                    f.write(chunk)
            return status, hdrs, total
    except urllib.error.HTTPError as exc:
        if exc.code == 304:
            return 304, {k.lower(): v for k, v in (exc.headers or {}).items()}, b""
        raise NetError("HTTP %d for %s" % (exc.code, url))
    except NetError:
        raise
    except (urllib.error.URLError, TimeoutError, ValueError, OSError) as exc:
        raise NetError("%s: %s" % (type(exc).__name__, exc))


def pick_latest_tag_entry(tags):
    """From /tags JSON, the entry with the highest version tuple as {"name", "sha"}, or None."""
    best = None
    for t in tags or []:
        name = (t or {}).get("name") or ""
        vt = _ver_tuple(name)
        if vt is None:
            continue
        if best is None or vt > best[0]:
            sha = ((t or {}).get("commit") or {}).get("sha") or ""
            best = (vt, {"name": name, "sha": sha})
    return best[1] if best else None


def pick_latest_tag(tags):
    """From /tags JSON, return the tag name with the highest version tuple, or None."""
    e = pick_latest_tag_entry(tags)
    return e["name"] if e else None


def _fetch_tags(stamp, timeout, use_etag=True):
    """The tags list as parsed JSON, or None (304 with a cached answer, or any failure).
    Records the ETag in the stamp. Returns (tags_or_None, status)."""
    headers = {"Accept": "application/vnd.github+json"}
    etag = (stamp or {}).get("tags_etag")
    if etag and use_etag:
        headers["If-None-Match"] = etag
    status, hdrs, body = _http_get(GITHUB_TAGS_URL, headers, timeout, max_bytes=MAX_API_BYTES)
    if status == 304:
        return None, 304
    tags = json.loads(body.decode("utf-8"))
    if hdrs.get("etag"):
        stamp["tags_etag"] = hdrs["etag"]
    return tags, status


def fetch_latest_tag(stamp, timeout=NETWORK_TIMEOUT_SECONDS):
    """Return (tag_name, updated_stamp) or (None, stamp) on any failure. Uses If-None-Match
    to save rate-limit budget when there is no change; the tag's commit SHA is kept in the
    stamp (`tags_latest_sha`)."""
    try:
        tags, status = _fetch_tags(stamp, timeout)
    except (NetError, ValueError):
        return (None, stamp)
    if status == 304:
        return ((stamp or {}).get("tags_latest"), stamp)
    entry = pick_latest_tag_entry(tags)
    if entry:
        stamp["tags_latest"] = entry["name"]
        stamp["tags_latest_sha"] = entry["sha"]
        return (entry["name"], stamp)
    return (None, stamp)


# ------------------------------------------------------------------- where am I installed

def _is_git_install(start=None):
    """A Method-4 install runs from an unpacked git tree; detect and return the repo root."""
    p = start or HERE
    for _ in range(6):
        if os.path.isdir(os.path.join(p, ".git")):
            return p
        parent = os.path.dirname(p)
        if parent == p:
            return None
        p = parent
    return None


def install_kind(here=None):
    """Which kind of install this file runs from — decides which update step the notice names.

      dev     the development tree (package.py is here): releases are BUILT from it, so
              overwriting it with a release would be circular. Refused.
      plugin  Claude Code's plugin cache: <config>/plugins/cache/<marketplace>/<plugin>/<ver>/...
              Claude Code owns that folder and its version bookkeeping, so the update goes
              through `claude plugin update`.
      git     an unpacked git checkout (Method 4): `git pull` is the update; refused.
      tree    a script or manual install (any other folder): download + upgrade.py.
    Returns (kind, info)."""
    here = os.path.abspath(here or HERE)
    if os.path.isfile(os.path.join(here, "package.py")):
        return ("dev", {"root": here})
    parts = os.path.normpath(here).split(os.sep)
    low = [p.lower() for p in parts]
    for i in range(len(low) - 4):
        if low[i] == "plugins" and low[i + 1] == "cache":
            config_dir = os.sep.join(parts[:i]) or os.sep
            return ("plugin", {"config_dir": config_dir, "marketplace": parts[i + 2],
                               "plugin": parts[i + 3], "version_dir": parts[i + 4],
                               "plugin_id": "%s@%s" % (parts[i + 3], parts[i + 2])})
    git_root = _is_git_install(here)
    if git_root:
        return ("git", {"root": git_root})
    return ("tree", {"root": here})


def _how_to_update_lines():
    """How THIS install updates - the user's own step; this module never runs it (R204 И-8)."""
    kind, info = install_kind()
    if kind == "plugin":
        return ["To update: in Claude Code run /plugin and update %s (or `claude plugin update %s`), "
                "then restart the session." % (info["plugin_id"], info["plugin_id"])]
    if kind == "git":
        return ["To update this git checkout: git -C \"%s\" pull" % info["root"]]
    if kind == "dev":
        return ["Development tree: releases are built here, nothing to update."]
    return ["To update this script install: run the installer again (install.ps1 on Windows, install.sh "
            "on macOS / Linux; it keeps your settings) - https://github.com/%s/%s/blob/main/INSTALL.md"
            % (GITHUB_OWNER, GITHUB_REPO)]


def format_full_message(local, latest):
    checked = _iso_now()[:10]
    parts = [
        "%s update available: %s -> %s (checked %s)" % (BANNER_HEAD, local,
                                                          latest.lstrip("vV"), checked),
    ]
    # R204 И-4: no fetched text here - the link is where the notes live.
    parts.append("What changed: https://github.com/%s/%s/releases/tag/%s"
                 % (GITHUB_OWNER, GITHUB_REPO, latest))
    parts.extend(_how_to_update_lines())
    parts.append("Skip for %d days: python \"%s\" --snooze" %
                 (DEFAULT_SNOOZE_DAYS, os.path.abspath(__file__)))
    parts.append("Disable checks entirely: set %s=0 (or NO_UPDATE_NOTIFIER=1)" % DISABLE_ENV)
    return "\n".join(parts)


def format_local_delta_message(local, previous_installed):
    """The after-an-update message. Short, factual, points at doctor for detail."""
    parts = [
        "%s updated: %s -> %s" % (BANNER_HEAD, previous_installed, local),
    ]
    changelog = read_local_changelog_section(local)
    if changelog:
        parts.append("")
        parts.append(changelog)
        parts.append("")
    parts.append("Run doctor.py for the full check:")
    parts.append("  python \"%s\"" % os.path.join(HERE, "doctor.py"))
    return "\n".join(parts)


def do_check(force=False):
    """Weekly check. Returns (action, payload).
    Actions: disabled, no-version, fresh, cached, no-net, up-to-date, snoozed, update."""
    if is_check_disabled():
        return ("disabled", None)
    local = read_local_version()
    if not local:
        return ("no-version", None)
    stamp = read_stamp()
    # A fresh stamp is only trustworthy for the version it was written against (R74;
    # goog37flash, R73): after an upgrade the cached pending_message still told the user to
    # update to the version they were already running, for up to the whole freshness window.
    # A missing installed_version (old stamps) also falls through to one real check.
    if (not force and stamp_is_fresh(stamp)
            and stamp.get("installed_version") == local):
        if stamp.get("pending_message"):
            return ("cached", stamp)
        return ("fresh", stamp)
    latest, stamp = fetch_latest_tag(stamp)
    if latest is None:
        stamp["consecutive_failures"] = int((stamp or {}).get("consecutive_failures") or 0) + 1
        stamp["last_error"] = "network"
        stamp["last_check_utc"] = _iso_now()
        write_stamp(stamp)
        return ("no-net", stamp)
    stamp["last_check_utc"] = _iso_now()
    stamp["consecutive_failures"] = 0
    stamp["last_error"] = None
    stamp["installed_version"] = local
    stamp["latest_seen"] = latest
    if not is_newer(latest, local):
        stamp["pending_message"] = None
        write_stamp(stamp)
        return ("up-to-date", {"local": local, "latest": latest})
    if snooze_active(stamp):
        stamp["pending_message"] = None
        write_stamp(stamp)
        return ("snoozed", {"local": local, "latest": latest,
                            "until": stamp.get("snoozed_until_utc")})
    # R204 И-4: the notice embeds NO text fetched at run time - the old path printed GitHub
    # release notes into the model's context at the end of a round (the directory's rule:
    # nothing that runs by itself may follow instructions fetched at run time). It names the
    # version and links the release page; the notes live there.
    msg = format_full_message(local, latest)
    stamp["pending_message"] = msg
    write_stamp(stamp)
    return ("update", {"local": local, "latest": latest, "message": msg})


def pending_notice():
    """For callers that just finished real work (orchestrate.py at the end of a round): the stamped
    daily check. Returns the text to show, or None. Never raises; writes only its own stamp
    (R204 И-8: the settings-file healing that ran here is gone - no settings file is written)."""
    try:
        action, payload = do_check()
    except Exception:                                    # noqa: BLE001 - a notice never crashes a round
        return None
    if action in ("update", "cached"):
        return (payload or {}).get("message") or (payload or {}).get("pending_message") or None
    return None


def do_local_delta():
    """LOCAL-ONLY. Compares HERE/VERSION to stamp['installed_version']. NO network.
    Fires exactly once after the installed copy changed underneath us (Claude Code updated the
    plugin, or the installer / upgrade.py ran). Returns (action, msg)."""
    if is_check_disabled():
        return ("disabled", None)
    local = read_local_version()
    if not local:
        return ("no-version", None)
    stamp = read_stamp()
    prev = stamp.get("installed_version") or local
    if not is_newer(local, prev):
        # First-ever run: seed the stamp so we know the baseline. Never fires a notice on the
        # first run: we do not know if the user just installed or has been on this version.
        if not stamp.get("installed_version"):
            stamp["installed_version"] = local
            write_stamp(stamp)
        return ("no-change", None)
    # Updated since last session: tell the user, and update the stamp so we do not repeat.
    msg = format_local_delta_message(local, prev)
    stamp["installed_version"] = local
    stamp["last_local_notice_utc"] = _iso_now()
    stamp["pending_message"] = None  # supersedes any older pending nag
    write_stamp(stamp)
    return ("local-update", msg)


# ------------------------------------------------------------------- commands

def cmd_check(args):
    action, payload = do_check(force=args.force)
    if action == "disabled":
        if args.verbose:
            print("%s update check disabled" % BANNER_HEAD)
    elif action == "no-version":
        if args.verbose:
            print("%s no VERSION file next to %s" % (BANNER_HEAD, __file__))
    elif action == "no-net":
        if args.verbose:
            print("%s network check failed; retrying with backoff" % BANNER_HEAD)
    elif action == "fresh":
        pass
    elif action == "up-to-date":
        if args.verbose:
            print("%s up to date (%s)" % (BANNER_HEAD, payload["local"]))
    elif action == "snoozed":
        if args.verbose:
            print("%s snoozed until %s" % (BANNER_HEAD, payload.get("until", "?")))
    elif action in ("update", "cached"):
        pm = (payload or {}).get("pending_message") or (payload or {}).get("message")
        if pm:
            print(pm)
    return 0


def cmd_hook(args):
    """Kept as a no-op for the session-start entry that script installs up to 1.129.x added to
    Claude Code's settings. It prints nothing, fetches nothing and writes nothing (R204 I-8); the
    update check runs at the end of a real round instead. The entry can be deleted by hand -
    INSTALL.md says where."""
    return 0


def cmd_snooze(args):
    stamp = read_stamp()
    days = args.snooze_days or DEFAULT_SNOOZE_DAYS
    until = _now_utc() + datetime.timedelta(days=days)
    stamp["snoozed_until_utc"] = until.strftime("%Y-%m-%dT%H:%M:%SZ")
    stamp["pending_message"] = None
    write_stamp(stamp)
    print("%s snoozed for %d days (until %s)" %
          (BANNER_HEAD, days, stamp["snoozed_until_utc"]))
    return 0


def cmd_show(args):
    """Show what would be sent. --show-what-would-be-sent."""
    print("The update check (--check, and the end of a real round) sends, at most once per %d hours:"
          % DEFAULT_INTERVAL_HOURS)
    print("  URL:     GET %s" % GITHUB_TAGS_URL)
    print("  Headers:")
    print("    User-Agent: %s" % _user_agent())
    print("    Accept:     application/vnd.github+json")
    stamp = read_stamp()
    if stamp.get("tags_etag"):
        print("    If-None-Match: %s   (saves rate limit - 304 no body)"
              % stamp.get("tags_etag"))
    print()
    print("  What GitHub sees: your IP, the URL and headers above, and the time.")
    print("  The installed version is deliberately NOT in the User-Agent.")
    print("  Nothing is downloaded or run, and no settings file is written: updating is your step.")
    print()
    print("Disable everything: set %s=0 (or NO_UPDATE_NOTIFIER=1, or CI=1)."
          % DISABLE_ENV)
    return 0


def cmd_status(args):
    """One VERDICT: is this install the newest release? Read-only (R204 I-8): it reports and names
    the update step; it never installs anything or changes a setting."""
    rows, fails = [], [0]

    def row(level, label, text, fix=None):
        rows.append("  [%s] %-12s: %s" % ({"ok": " ok ", "fail": "FAIL", "warn": "warn"}[level],
                                           label, text))
        for f in ([fix] if isinstance(fix, str) else fix or []):
            rows.append("         fix: %s" % f)
        if level == "fail":
            fails[0] += 1

    kind, info = install_kind()
    local = read_local_version()
    row("ok", "install", "%s (%s), version %s" % (HERE, kind, local or "unknown"))
    if kind in ("dev", "git"):
        row("ok" if kind == "dev" else "warn", "updates",
            "development tree - releases are BUILT here, nothing to update" if kind == "dev"
            else "git checkout - update it with: git -C \"%s\" pull" % info["root"])
    latest, why = None, None
    if is_check_disabled():
        row("fail", "checks", "update checks are switched off in this environment",
            "remove %s=0 / %s / %s from it" % (DISABLE_ENV, NO_UPDATE_NOTIFIER_ENV, CI_ENV))
    else:
        try:
            action, payload = do_check(force=True)
            if isinstance(payload, dict) and action in ("up-to-date", "update", "snoozed"):
                latest = payload.get("latest")
            elif action == "no-net":
                why = "network"
            else:
                why = action
        except Exception as exc:                         # noqa: BLE001 - a status report never dies here
            why = type(exc).__name__
    behind = bool(latest and local and is_newer(latest, local))
    if latest is None and not is_check_disabled():
        row("warn", "newest", "could not ask GitHub: %s" % (why or "unknown"))
    elif latest and not behind:
        row("ok", "newest", "%s - this is the newest release" % latest)
    elif behind:
        row("fail", "newest", "%s is out, this install is %s" % (latest, local), _how_to_update_lines())
    print("%s update status" % BANNER_HEAD)
    print("\n".join(rows))
    if fails[0]:
        print("VERDICT: FAIL - %d problem(s) above, each with what fixes it" % fails[0])
        return 1
    print("VERDICT: OK - this install is the newest release (or one is not known)")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true",
                    help="daily check, respecting the stamp (default)")
    ap.add_argument("--hook", action="store_true",
                    help="no-op kept for older session-start entries (see INSTALL.md)")
    ap.add_argument("--force", action="store_true",
                    help="--check: ignore the stamp")
    ap.add_argument("--verbose", "-v", action="store_true",
                    help="print all outcomes, not just news")
    ap.add_argument("--snooze", action="store_true",
                    help="decline the notice for --snooze-days days")
    ap.add_argument("--snooze-days", type=int, default=None,
                    help="days to snooze (default: %d)" % DEFAULT_SNOOZE_DAYS)
    ap.add_argument("--show-what-would-be-sent", action="store_true", dest="show",
                    help="audit the outbound request without making it")
    ap.add_argument("--status", action="store_true",
                    help="one VERDICT: is this install the newest release?")
    a = ap.parse_args()
    if a.hook:
        return cmd_hook(a)
    if a.status:
        return cmd_status(a)
    if a.snooze:
        return cmd_snooze(a)
    if a.show:
        return cmd_show(a)
    return cmd_check(a)


if __name__ == "__main__":
    sys.exit(main())
