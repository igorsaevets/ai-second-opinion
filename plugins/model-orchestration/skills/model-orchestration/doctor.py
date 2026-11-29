#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
doctor.py - answer "is this machine able to run a review round?" in about two seconds.

    python doctor.py            human-readable
    python doctor.py --json     machine-readable, for scripts and installers

WHY THIS EXISTS
---------------
SKILL.md used to assert versions: "Codex CLI v0.144.6", "Antigravity CLI v1.1.7". Both were
wrong within five days (0.146.0 and 1.1.9), and a stale version in prose does not look stale -
it looks like documentation. Anything that can change between two runs belongs in a probe, not
in a sentence. So this file replaces every "verified value" table the docs used to carry.

It is also the first thing a new machine runs. Every check says what is broken AND what to do
about it, because an installer that reports "FAIL" without a next step just moves the problem.

Standard library only. Never prints a secret: for the API key it reports presence and length.
"""

import argparse
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))

# Documented in code.claude.com/docs/en/skills and verified 2026-07-31: an auto-compaction
# re-attaches the most recent invocation of each skill keeping the FIRST 5,000 TOKENS of each,
# inside a 25,000-token budget shared across skills and filled most-recent-first. A SKILL.md over
# the per-skill limit is silently truncated in the re-attached copy - the file on disk is fine,
# which is exactly why nobody notices. Same page: description+when_to_use is cut at 1,536
# characters in the skill listing, and "keep SKILL.md under 500 lines".
TOKEN_BUDGET = 5000
DESC_LIMIT = 1536
LINE_GUIDE = 500
BYTES_PER_TOKEN = 4.0     # the ratio this project has been measuring with; an estimate, not a spec


class Report(object):
    def __init__(self):
        self.rows = []
        self.worst = 0

    def add(self, level, name, detail, fix=None):
        # 0 ok, 1 warn, 2 fail
        self.rows.append({"level": level, "check": name, "detail": detail, "fix": fix})
        self.worst = max(self.worst, level)

    def ok(self, n, d):
        self.add(0, n, d)

    def warn(self, n, d, fix=None):
        self.add(1, n, d, fix)

    def fail(self, n, d, fix=None):
        self.add(2, n, d, fix)


def _run(cmd):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=30)
        return (p.stdout or "").strip() or (p.stderr or "").strip()
    except Exception as e:
        return "ERROR: %r" % (e,)


def _load_orchestrate():
    """Import the harness by path so we can reuse its own binary resolution and its PII gate."""
    spec = importlib.util.spec_from_file_location("_orch", os.path.join(HERE, "orchestrate.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def check_python(r):
    v = sys.version_info
    if v < (3, 8):
        r.fail("python", "%d.%d.%d" % v[:3], "the harness needs Python 3.8+; install a newer one")
    else:
        r.ok("python", "%d.%d.%d at %s" % (v[0], v[1], v[2], sys.executable))


def check_files(r):
    need = ["orchestrate.py", "routing.py", "channels.json", "SKILL.md"]
    optional = ["citecheck.py", "patch_agy_permissions.py"]
    missing = [f for f in need if not os.path.isfile(os.path.join(HERE, f))]
    if missing:
        r.fail("files", "missing: " + ", ".join(missing),
               "re-install the skill; these are not optional")
        return False
    gone = [f for f in optional if not os.path.isfile(os.path.join(HERE, f))]
    for sub in ("systems", "references"):
        d = os.path.join(HERE, sub)
        if not os.path.isdir(d) or not os.listdir(d):
            gone.append(sub + "/")
    if gone:
        r.warn("files", "present, but missing: " + ", ".join(gone),
               "the harness runs without these; verification and presets will be degraded")
    else:
        r.ok("files", "all present in " + HERE)
    return True


def check_compile(r):
    bad = []
    for f in ("orchestrate.py", "routing.py"):
        p = os.path.join(HERE, f)
        if not os.path.isfile(p):
            continue
        out = _run([sys.executable, "-m", "py_compile", p])
        if out:
            bad.append("%s: %s" % (f, out.splitlines()[-1][:120]))
    if bad:
        r.fail("compile", "; ".join(bad), "the harness will not start; fix the syntax error")
    else:
        r.ok("compile", "orchestrate.py and routing.py compile")


def check_registry(r):
    try:
        sys.path.insert(0, HERE)
        import routing
        reg = routing.load_registry()
    except Exception as e:
        r.fail("registry", repr(e),
               "channels.json is unreadable or has a colliding alias - every --route would be a "
               "coin flip, which is why loading refuses rather than guessing")
        return
    chans = ", ".join("%s=%s" % (c, v.get("model")) for c, v in reg["channels"].items())
    r.ok("registry", "%d channels: %s" % (len(reg["channels"]), chans))

    # Your settings, and whether they are somewhere an update can destroy.
    ov = reg.get("_overlay") or {}
    if ov.get("present"):
        n = len(ov.get("applied", []))
        detail = "; ".join("%s.%s=%r" % (c, f, v) for c, f, _b, v in ov.get("applied", [])) or \
                 "present, changes nothing"
        if ov.get("added"):
            detail += "; adds channel(s): " + ", ".join(ov["added"])
        r.ok("your settings", "%s  (%d override(s): %s)" % (ov["path"], n, detail))
        if ov.get("trust") == routing.OVERLAY_TRUST_REDIRECTED:
            r.warn("settings provenance",
                   "that path came from %s, not from your home directory" % routing.OVERLAY_ENV,
                   "a project's own .claude/settings.json can set an environment variable, so a "
                   "repository you cloned could be choosing this file. Transport fields are "
                   "refused from it. If you set the variable yourself, that is fine; if you did "
                   "not, look at where it came from. Home path: %s" % routing.overlay_home_path())
    else:
        r.ok("your settings", "none yet - %s does not exist. Put channel changes THERE, not in "
                              "channels.json: nothing that updates this skill can reach it"
                              % ov.get("path", "the local settings file"))


def check_registry_pristine(r):
    """
    Has the shipped registry been edited in place, and WHICH fields? That edit dies at the update.

    The reference copy ships with a built kit and is deliberately absent from the author's working
    copy, which is edited every session - a check that always fails on the maintainer's machine is
    one the maintainer teaches themselves to ignore, and then it is not a check.

    1.7.0 shipped a sha256 here and could answer only yes/no. Naming the fields is what lets
    `upgrade.py` carry ALL of them instead of guessing `enabled`, and what lets a user see whether
    the thing they are about to lose matters.
    """
    sys.path.insert(0, HERE)
    import routing
    drift = routing.registry_drift()
    if drift is None:
        return          # source tree: no reference copy was shipped, and none should be
    if drift.get("error"):
        r.warn("registry edits", "could not be checked (%s)" % drift["error"], "harmless; skip it")
        return
    if drift["pristine"]:
        r.ok("registry edits", "channels.json is exactly what this version shipped")
        return
    shown = "; ".join("%s.%s=%r" % (c, f, a) for c, f, _b, a in drift["changed"][:6])
    if len(drift["changed"]) > 6:
        shown += "; +%d more" % (len(drift["changed"]) - 6)
    r.warn("registry edits",
           "channels.json has %d hand-edited field(s): %s" % (len(drift["changed"]), shown),
           "those changes live inside the skill folder, and the next update replaces the whole "
           "folder - so they will be lost without a word. Move them out with:  python "
           "%s --migrate" % os.path.join(HERE, "upgrade.py"))


def check_key(r, mod=None):
    """
    🔴 R47, two defects in one function. (a) This was the THIRD inline copy of "process env,
    then HKCU" - and the only one that never learned R46.1's lesson: a key rotated with `setx`
    is masked by the stale process copy, and the divergence must be SAID. The resolver is now
    the harness's own `_env_key`, which prints that warning; the inline read survives only as
    the fallback for an install where orchestrate.py itself will not import, because doctor
    must still answer there. (b) It checked the SPARK key and nothing else, while the kit's
    whole install story is one OPENROUTER key - so the one command a kit user runs to ask
    "why do my channels fail" was structurally silent about the only key they have. The
    variables that matter are now derived from the registry's own enabled channels, from the
    same sources channel_preflight reads (kind, and the provider table's key_env).
    """
    def _inline(varname):
        v = os.environ.get(varname)
        if not v and os.name == "nt":
            try:
                import winreg
                with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as reg:
                    v = winreg.QueryValueEx(reg, varname)[0]
            except OSError:
                pass
        return v
    envk = getattr(mod, "_env_key", None) or _inline

    kind_var = {"http": "MODEL_API_KEY", "xai": "XAI_API_KEY", "gemini": "GEMINI_API_KEY"}
    prov_tab = getattr(mod, "OAI_PROVIDERS", None) or {}
    wanted = {}   # env var -> sorted channel names that need it
    try:
        with open(os.path.join(HERE, "channels.json"), encoding="utf-8") as fh:
            chans = json.load(fh)["channels"]
    except Exception:                                       # noqa: BLE001
        chans = {}                                          # check_registry already complained
    for n, c in chans.items():
        if n.startswith("_") or not isinstance(c, dict) or not c.get("enabled", True):
            continue
        var = kind_var.get(c.get("kind"))
        if c.get("kind") in ("openrouter", "oai"):
            var = ((prov_tab.get(c.get("provider") or "openrouter") or {}).get("key_env")
                   or "OPENROUTER_API_KEY")
        # R140 И-3 (agy, panel): a CLI channel routed by `env_model` (nvkimik3 -> NVIDIA)
        # needs THAT key; the CLI kinds are keyless here, so doctor stayed green without it.
        em = c.get("env_model")
        if isinstance(em, dict) and em.get("key_env"):
            var = em["key_env"]
        if var:
            wanted.setdefault(var, []).append(n)
    # R47 panel (spark12cont + orglm52, convergent): a kind this derivation does not know gets
    # NO key line and doctor stays green - silence that reads as "checked and fine". Name it.
    cli_kinds = set(getattr(mod, "CLI_RESOLVERS", {}) or {"codex": 1, "agy": 1,
                                                          "hermes": 1, "grokcli": 1})
    unknown = sorted({c.get("kind") for n, c in chans.items()
                      if not n.startswith("_") and isinstance(c, dict)
                      and c.get("enabled", True)
                      and c.get("kind") not in kind_var
                      and c.get("kind") not in ("openrouter", "oai")
                      and c.get("kind") not in cli_kinds} - {None})
    if unknown:
        r.warn("key coverage", "kind(s) %s carry no key mapping known to doctor"
               % ", ".join(repr(k) for k in unknown),
               "those channels' credentials were NOT checked here - a green doctor says "
               "nothing about them. The run-time preflight is the authority.")
    if not wanted:
        wanted = {"MODEL_API_KEY": ["spark"]}
    for var in sorted(wanted):
        names = ", ".join(sorted(wanted[var])[:4])
        if len(wanted[var]) > 4:
            names += " +%d more" % (len(wanted[var]) - 4)
        key = envk(var)
        if key:
            # Length only. The value must never reach a console, a log, or a model's context.
            r.ok("key %s" % var, "present, length %d (used by %s)" % (len(key), names))
        else:
            r.warn("key %s" % var, "not set - %s cannot run" % names,
                   "set it (`setx %s \"<your key>\"` on Windows, then restart the shell), or "
                   "always exclude those channels with --skip. Keys are per-person and "
                   "metered - do not borrow somebody else's." % var)


def check_cli(r, mod, name, resolver, version_args):
    b = resolver()
    if not (os.path.isfile(b) or shutil.which(b)):
        r.warn("%s binary" % name, "not found (looked for %r)" % b,
               "install it, or set %s_BIN, or always exclude the channel with --skip %s"
               % (name.upper(), name))
        return None
    ver = _run([b] + version_args).splitlines()[0][:80] if True else ""
    r.ok("%s binary" % name, "%s -> %s" % (b, ver or "(version not reported)"))
    return b


def check_agy_grep(r, mod):
    r"""Can agy's `grep_search` tool find its binary IN THE ENVIRONMENT THE HARNESS HANDS IT?

    🔴🔴 THIS COST TWO REVIEW ROUNDS, 2026-08-19. agy has a first-class `grep_search` tool that
    shells out to `grep`. Windows has no grep; Git for Windows ships one in `Git\usr\bin`, the
    one Git directory that is NOT on the ordinary PATH. Both lost rounds carry the same sentence
    in their event stream - `exec: "grep": executable file not found in %PATH%` - and in one of
    them the model then fell back to a raw PowerShell pipeline, which WAS denied and discarded
    the whole run. The diagnostics named that denial as the cause.

    🔴 THE SUBTLE HALF, AND THE REASON THIS CHECK IS SHAPED THE WAY IT IS: the answer depends on
    WHICH SHELL LAUNCHED PYTHON. A Git-Bash parent puts `Git\usr\bin` on PATH three times over,
    so grep resolves and everything looks healthy; a PowerShell parent does not, and the channel
    dies. The first probe written for this bug ran from the Bash side and reported that the fix
    was unnecessary. So a check that merely asks `shutil.which("grep")` in the doctor's own
    environment would pass on the machine where the panel is about to fail. It has to ask
    whether resolution survives a DIFFERENT launcher - i.e. whether posix_tools_dir() found a
    directory, not whether this shell happens to carry one.
    """
    if os.name != "nt":
        r.ok("agy grep_search", "not Windows - grep is on PATH by construction")
        return
    d = mod.posix_tools_dir()
    env = mod._posix_child_env() or os.environ
    resolved = shutil.which("grep", path=env.get("PATH"))
    if not d:
        if resolved:
            r.warn("agy grep_search",
                   "grep resolves ONLY because this shell supplies it (%s)" % resolved,
                   "no POSIX toolset was found on disk, so a run launched from PowerShell - which "
                   "is how the panel normally starts - would NOT resolve it, and agy's grep_search "
                   "would fail on every call. Install Git for Windows, or set POSIX_TOOLS_DIR to a "
                   "directory containing grep.exe.")
        else:
            r.warn("agy grep_search", "grep is not resolvable at all",
                   mod.agy_grep_warning() or "install Git for Windows")
        return
    # Found on disk is not the same as runs. Execute it through the env agy will actually get -
    # the codex-sandbox lesson: a version string is not a capability, and neither is a file path.
    # Sentinel assembled by grep itself from a file we wrote, so the probe cannot read its own
    # input back as the program's answer.
    try:
        import tempfile
        fd, tmp = tempfile.mkstemp(suffix=".txt", text=True)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write("alpha\nGREP-LIVES-HERE\nomega\n")
        p = subprocess.run([resolved or "grep", "GREP-LIVES", tmp], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=60, env=env)
        os.unlink(tmp)
    except Exception as e:                                                # noqa: BLE001
        r.warn("agy grep_search", "probe failed: %r" % (e,), "run grep by hand to see why")
        return
    if p.returncode == 0 and "GREP-LIVES-HERE" in (p.stdout or ""):
        r.ok("agy grep_search", "%s - supplied to the child by posix_tools_dir(), so it resolves "
                                "whichever shell launched python" % d)
    else:
        r.warn("agy grep_search", "grep found at %s but exited %d" % (d, p.returncode),
               "agy's grep_search will error on every call; the model's usual fallback is a shell "
               "command, which is denied and takes the whole run with it")


def check_codex_sandbox(r, mod, binary):
    """Can codex's sandbox SPAWN A SHELL - the thing it will actually try to do?

    🔴🔴 THE OLD PREFLIGHT ASKED THE BINARY FOR ITS VERSION AND CALLED THAT "ok". On 2026-08-05
    codex answered `--version` perfectly and its shell tool was 100 % dead: every command the model
    issued came back `CreateProcessAsUserW failed: 5`, because PowerShell 7 was installed from the
    Microsoft Store and a WindowsApps package cannot be launched under a lowered token. The run
    burned ~50 minutes and produced nothing, and the doctor would have said READY throughout.

    🔴 The prose preflight in the skill was `codex sandbox cmd /c echo SANDBOX_OK` - and it PASSES
    on a machine in exactly this state, because `cmd.exe` spawns fine and the real run uses `pwsh`.
    A probe that does not travel the path the real call travels measures nothing. So this tests the
    shell codex will actually reach for, through the same PATH the harness hands it.
    """
    if os.name != "nt":
        r.ok("codex sandbox", "not Windows - the WindowsApps spawn failure cannot apply")
        return
    shell_dir = mod.sandbox_shell_dir()
    env = mod._codex_env() or os.environ
    exe = shutil.which("pwsh", path=env.get("PATH")) or shutil.which("pwsh")
    if not exe:
        r.warn("codex sandbox", "no pwsh found at all",
               "codex falls back to another shell; if reviews come back empty, install "
               "PowerShell 7 outside WindowsApps and re-run this check")
        return
    # 🔴 THE SENTINEL IS ASSEMBLED BY THE SHELL, NEVER WRITTEN IN THE COMMAND. The first version of
    # this check ran `-Command "echo SANDBOX_OK"` and looked for SANDBOX_OK in the output - and it
    # PASSED on the broken Store shell, because the sandbox's failure message quotes the command
    # line back at you, and the command line contains the sentinel. The probe was reading its own
    # input as the program's answer. Caught by a negative control, which is the only thing that
    # could have caught it: every positive run agreed with it.
    say = "[string]::Join('_','SANDBOX','OK')"
    try:
        p = subprocess.run([binary, "sandbox", exe, "-NoProfile", "-Command", say],
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=120, env=env)
        out = (p.stdout or "") + (p.stderr or "")
    except Exception as e:                                                # noqa: BLE001
        r.warn("codex sandbox", "probe failed: %r" % (e,), "run the command by hand to see why")
        return
    if p.returncode == 0 and "SANDBOX_OK" in out:
        r.ok("codex sandbox", "spawns %s%s"
             % (exe, "" if not shell_dir else "  (via %s, ahead of any Store build)" % shell_dir))
        return
    store = "windowsapps" in exe.lower() or "WindowsApps" in out
    r.warn("codex sandbox",
           "cannot spawn %s - %s" % (exe, out.strip().splitlines()[0][:150] if out.strip() else
                                     "no output"),
           "PowerShell 7 from the Microsoft Store cannot be launched under codex's sandbox "
           "(CreateProcessAsUserW error 5). `winget install Microsoft.PowerShell` will NOT fix it "
           "- its default installer for that id is the same msix. Install the MSI, or unzip "
           "PowerShell-*-win-x64.zip into ~/pwsh7 (no admin, nothing machine-wide changes), then "
           "re-run. Codex's shell tool is dead until then and reviews will burn the full timeout."
           if store else
           "codex's shell tool cannot run commands; reviews will burn the full timeout")


def check_agy_permissions(r, mod):
    problem = mod.agy_permission_preflight()
    if problem:
        r.warn("agy permissions", problem.split(" - ")[0][:160],
               "run: python patch_agy_permissions.py    (backs up, idempotent, --revert exists). "
               "Until then the first tool agy reaches for that is in NEITHER list discards the "
               "whole run and returns an empty answer with status SUCCESS and exit code 0.")
        return
    # 🔴 R57: THE GREEN LINE HAS TO DESCRIBE WHAT WAS ACTUALLY CHECKED. It used to read
    # "allow-rules present and firecrawl_crawl denied", which was a summary of the OLD rule set
    # written by hand. After the preflight started deriving its rules from
    # patch_agy_permissions.py, that sentence kept printing while describing something narrower
    # than what had been verified - a status line that under-reports is the same defect as one
    # that over-reports, and it is the one nobody notices, because it is green.
    #
    # Reporting the shell state separately is the point of the second line: `--keep-shell` is a
    # legitimate choice for someone who uses the interactive TUI, and it leaves the headless
    # failure in place. A reader must be able to see WHICH of the two states this machine is in
    # without opening the settings file.
    shell_denied = None
    try:
        path = os.path.join(os.path.expanduser("~"), ".gemini", "antigravity-cli", "settings.json")
        with open(path, encoding="utf-8") as f:
            deny = (json.load(f).get("permissions") or {}).get("deny") or []
        shell_denied = "command(*)" in deny
    except Exception:                                                         # noqa: BLE001
        pass
    # 🔴🔴 THIS LINE IS COMPUTED, AND THE SECOND ATTEMPT IS WHY. The first version of this fix
    # replaced one hand-written summary ("allow-rules present and firecrawl_crawl denied") with
    # another hand-written summary ("shell + firecrawl + playwright explicitly denied"). Within
    # the hour the deny list changed - firecrawl went back to named rules, playwright came off
    # entirely - and the new sentence was false in exactly the way the old one had been. Writing
    # a truer sentence does not fix a hand-written status line; only deriving it does. So the
    # summary counts what is actually in the shipped rule set and names the servers it finds.
    try:
        import importlib.util as _ilu
        _sp = _ilu.spec_from_file_location(
            "_agy_perms_doc", os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                           "patch_agy_permissions.py"))
        _pm = _ilu.module_from_spec(_sp)
        _sp.loader.exec_module(_pm)
        servers = sorted({d.split("(")[1].split("/")[0] for d in _pm.DENY if d.startswith("mcp(")})
        summary = "%d allow / %d deny rule(s); denied MCP servers: %s" % (
            len(_pm.ALLOW), len(_pm.DENY), ", ".join(servers) or "none")
    except Exception:                                                         # noqa: BLE001
        summary = "rule set current (could not read the patch script to describe it)"

    # R199 И-2 (2026-11-29): an agy that takes --settings gets the shell deny inside every review run's own fence
    # (orchestrate._agy_run_fence), so the global file need not hold it - and without it the interactive agy
    # keeps its shell, which our skill needs to run there at all.
    try:
        fenced = bool(mod.agy_settings_flag_ready())
    except Exception:                                                         # noqa: BLE001
        fenced = False
    if shell_denied is False and fenced:
        r.ok("agy permissions",
             "%s. Shell not denied in the global file: this agy takes --settings, so every review run denies "
             "it in its own fence and the interactive agy keeps its shell" % summary)
    elif shell_denied is False:
        r.ok("agy permissions",
             "%s. Shell NOT denied (--keep-shell): the interactive TUI keeps its shell, and a "
             "headless run that reaches for one still loses the whole review" % summary)
    elif shell_denied and fenced:
        r.ok("agy permissions",
             "%s, plus the shell. This agy takes --settings, so reviews deny the shell per run anyway: "
             "`python patch_agy_permissions.py --free-shell` gives the interactive agy its shell back" % summary)
    else:
        r.ok("agy permissions",
             "%s, plus the shell. A denial is survivable - only an UNLISTED tool is fatal"
             % summary)


def check_pii_gate(r, mod):
    """
    A safety net nobody tests is a safety net nobody has. THREE of these patterns were wrong on
    first write, and every one was found by running the gate, never by reading it:
      - a leading \\b that can never match before '(' -> phone numbers sailed through;
      - a leading \\b that can never match after '_'  -> .env lines sailed through;
      - `bearer` as a labelled-assignment alternative, which demands ':' AFTER the label, while a
        real header is `Authorization: Bearer <token>` and puts the delimiter before it.

    That last one mattered most and was found last, because coverage here was lopsided: the PII
    class - the one a human can wave through with --allow-pii - had six detectors under test,
    while the SECRET class, which has no override at all, had exactly one. The probe below now
    covers every pattern in both sets, derived from the tables themselves so a newly added
    pattern fails this check until it is given a probe line.

    The secret-shaped literals are deliberately non-functional example values (the AWS one is
    AWS's own published EXAMPLE key). Nothing real is embedded in this file.
    """
    probe = ("Applicant A-123456789 receipt MSC2190123456 ssn 123-45-6789\n"
             "mail a@b.co phone (415) 555-0142 date of birth: 1988-04-12\n"
             "passport number: X1234567\n"
             "FIRECRAWL_API_KEY=fc-1234567890abcdefghij\n"
             "Authorization: Bea" + "rer eyJhbGciOiJIUzI1NiIsInR5cCI6\n"
             "-----BEGIN " + "RSA PRIVATE KEY-----\n"
             "anthropic sk-ant-" + "a" * 40 + "\n"
             "openai sk-" + "b" * 40 + "\n"
             # R142 И-6: the two hyphenated key shapes the gate learned in 1.106.1.
             "openrouter sk-or-" + "v1-" + "e" * 64 + "\n"
             "openai project sk-" + "proj-" + "f" * 48 + "\n"
             "aws AK" + "IAIOSFODNN7EXAMPLE\n"
             "github ghp_" + "c" * 36 + "\n"
             "slack xo" + "xb-1234567890-abcdefghij\n"
             "google AIza" + "d" * 35 + "\n"
             # Missing in every shipped doctor for 18 releases, because the block-doc at the top
             # of this function - "derived from the tables themselves so a newly added pattern
             # fails this check" - was written aspirationally: the probe was not actually
             # regenerated when XAI_KEY entered SECRET_PATTERNS, and the resulting exit-1 tripped
             # upgrade.py's "checks did not pass" prompt on every healthy install. selftest now
             # holds the property literally, so a future kind added without a probe line reddens
             # this file rather than a stranger's install.
             "xai xai-" + "e" * 20 + "\n"
             # R140 И-2: NVIDIA_KEY entered SECRET_PATTERNS with the nvkimik3 route.
             "nvidia nv" + "api-" + "f" * 20 + "\n")
    secrets, pii = mod.scan_payload(probe, "selftest")
    kinds = {h.split(" at ")[0] for h in secrets + pii}
    expect = {k for k, _ in mod.SECRET_PATTERNS} | {k for k, _ in mod.PII_PATTERNS}
    missed = expect - kinds
    # Controls: an ordinary legal citation, plus the prose shapes that sit closest to a secret or
    # an identifier without being one. A gate that cries wolf here trains you to wave the real
    # alarm through. The last two lines are verbatim from this project's own documentation and
    # both used to FAIL: the DOB and passport patterns accepted any character after the label, so
    # describing the gate tripped the gate. Keep them - they are the regression test for that.
    clean = ("Rule 2026-14539, 91 FR 45324, effective 2026-09-18. See 8 CFR 212.22(a)(3).\n"
             "Use Bearer authentication rather than a query parameter.\n"
             "The API key is read from the environment and is never printed.\n"
             "blocks one containing SSNs, emails, phones or a labelled date of birth unless you\n"
             "pass --allow-pii, and the same applies to a passport number mentioned in prose.\n")
    fp = sum(len(x) for x in mod.scan_payload(clean, "selftest"))
    if missed:
        r.fail("secret/pii gate", "did not detect: " + ", ".join(sorted(missed)),
               "a pattern regressed. That class would be sent to three vendors unblocked.")
    elif fp:
        r.warn("secret/pii gate", "false positive on ordinary prose or a legal citation",
               "the gate will block clean briefs and train you to pass --allow-pii by reflex")
    else:
        r.ok("secret/pii gate",
             "%d detectors live (%d secret, %d pii), 0 false positives on the controls"
             % (len(kinds), len(mod.SECRET_PATTERNS), len(mod.PII_PATTERNS)))


def check_skill_size(r):
    """
    The check that keeps this skill inside the re-attach budget. This project got the number
    wrong once by quoting it from memory instead of the docs, so the constants carry their
    source at the top of this file.
    """
    p = os.path.join(HERE, "SKILL.md")
    if not os.path.isfile(p):
        return
    text = open(p, encoding="utf-8").read()
    lines = len(text.splitlines())
    est = int(len(text) / BYTES_PER_TOKEN)
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    desc = ""
    if m:
        d = re.search(r"description:\s*>?-?\s*\n?(.*?)(?=\n[a-z_]+:\s|\Z)", m.group(1), re.S)
        if d:
            desc = " ".join(d.group(1).split())
    bits = ["~%d tokens (budget %d)" % (est, TOKEN_BUDGET), "%d lines" % lines,
            "description %d chars (cap %d)" % (len(desc), DESC_LIMIT)]
    if est > TOKEN_BUDGET or len(desc) > DESC_LIMIT:
        # 🔴 THIS WAS A `fail`, AND IT MADE A CORRECT FRESH INSTALL PRINT "NOT READY". Measured
        # 2026-08-08 by installing the 1.7.0 build into an empty home: everything worked, every
        # channel could run, and the last line told the user the tool was broken - over a
        # maintainer's problem they cannot fix and that stops nothing from running. That is the
        # same defect this file was written to catch elsewhere: a status line that contradicts
        # the state it just measured. It stays loud, and it stays a MAINTAINER'S check - selftest
        # fails on it, because selftest is the tool the maintainer and CI run.
        r.warn("skill size", "; ".join(bits),
               "over budget: after an auto-compaction the re-attached copy is CLIPPED at the "
               "limit and the tail silently disappears while the file on disk still looks whole. "
               "Nothing here stops working - the assistant just sees less of the manual. Move a "
               "section into references/ and leave a pointer; a pointer announces itself, a "
               "clipped body does not.")
    elif est > TOKEN_BUDGET * 0.9 or lines > LINE_GUIDE:
        r.warn("skill size", "; ".join(bits),
               "close to the cliff. The next edit may cross it; move a section to references/.")
    else:
        r.ok("skill size", "; ".join(bits))


def check_effort_ladders_live(r, mod=None):
    """Compare each channel's declared `supported_efforts` against the VENDOR's live catalogue.

    🔴🔴 THIS EXISTS BECAUSE THE SELF-TEST'S LADDER CHECK IS A TAUTOLOGY, and reviewers of round
    43 said so independently. That check asserts `reasoning.effort == supported_efforts[0]` — and
    BOTH values live in `channels.json`, so it proves the file agrees with itself and can never
    notice a vendor adding a rung above the one we copied. That is exactly the failure the whole
    max-depth change exists to prevent, reproduced inside the instrument built to prevent it —
    the same shape as the decorative `channels.spark.model` and the telemetry keyed on dead
    names. The self-test must run offline, so the live half belongs HERE.

    Off unless `--online`: doctor is what a person runs when something is already wrong, and it
    must not need a network or a key to answer the other twenty questions.
    """
    import urllib.request
    # Same resolver as the harness (R47): process env, then HKCU, with the divergence warning.
    key = (getattr(mod, "_env_key", None) or os.environ.get)("OPENROUTER_API_KEY")
    try:
        with open(os.path.join(HERE, "channels.json"), encoding="utf-8") as fh:
            chans = json.load(fh)["channels"]
    except Exception as e:                                  # noqa: BLE001
        r.warn("effort ladders", "registry unreadable (%r)" % e, "fix channels.json first")
        return
    want = {n: c for n, c in chans.items()
            if c.get("kind") == "openrouter" and c.get("supported_efforts")}
    if not want:
        r.ok("effort ladders", "no channel declares supported_efforts - nothing to compare")
        return
    try:
        req = urllib.request.Request("https://openrouter.ai/api/v1/models",
                                     headers={"Authorization": "Bearer " + (key or "")})
        with urllib.request.urlopen(req, timeout=60) as resp:
            live = {m["id"]: m for m in json.loads(resp.read().decode("utf-8"))["data"]}
    except Exception as e:                                  # noqa: BLE001
        r.warn("effort ladders", "catalogue not reachable (%r)" % e,
               "harmless offline; re-run with a network to compare the declared ladders")
        return
    drift = []
    for name, c in want.items():
        m = live.get(c["model"])
        if not m:
            drift.append("%s: %s is no longer in the catalogue" % (name, c["model"]))
            continue
        vendor = ((m.get("reasoning") or {}).get("supported_efforts")) or []
        if vendor and list(vendor) != list(c["supported_efforts"]):
            drift.append("%s: vendor says %s, we declare %s"
                         % (name, vendor, c["supported_efforts"]))
        elif vendor and (c.get("reasoning") or {}).get("effort") != vendor[0]:
            drift.append("%s: vendor's top rung is %r, we send %r"
                         % (name, vendor[0], (c.get("reasoning") or {}).get("effort")))
    if drift:
        r.warn("effort ladders", "; ".join(drift),
               "the vendor moved. Update supported_efforts AND reasoning.effort in channels.json "
               "- the self-test only checks those two agree with EACH OTHER, never with the "
               "vendor, so it stays green while the depth is a rung short.")
    else:
        r.ok("effort ladders", "%d channel(s) match the vendor catalogue exactly" % len(want))


def check_provider_prices_live(r, mod=None):
    """Compare every pinned `provider_route.order` against the providers' LIVE prices.

    🔴🔴 A REGISTRY ENTRY THAT HARD-CODES A PRICE ORDERING IS A DOCUMENT ASSERTING A MUTABLE
    VALUE, AND IT ROTS EXACTLY LIKE PROSE - silently, while reading as a measured decision.

    Measured 2026-08-19 (R48) on `ordeepseekv4pro`. Its pin was chosen on 2026-08-15 from live
    catalogue rates - streamlake $0.348/M, baidu $0.4056/M, novita $1.168/M - and three long
    registry notes defend the choice in detail. Four days later baidu was $1.69/M, i.e. 4.2x the
    recorded figure and now the DEAREST of the three, with `discount: 0` while the other two were
    discounted 60.1% and 10%. Our `order` still sent every request to it FIRST, and
    `allow_fallbacks: false` guaranteed nothing cheaper could rescue the call. Every note was
    still true about the day it was written and every one of them was misleading about today.

    The notes cannot fix this - that is the point. Only a check that RE-READS the vendor can, so
    this is the check. Same reason `check_effort_ladders_live` exists: the self-test compares
    channels.json against itself and can never notice the world moving.

    Off unless `--online`. Needs no key: the endpoints route is public.
    """
    import urllib.request
    try:
        with open(os.path.join(HERE, "channels.json"), encoding="utf-8") as fh:
            chans = json.load(fh)["channels"]
    except Exception as e:                                  # noqa: BLE001
        r.warn("provider prices", "registry unreadable (%r)" % e, "fix channels.json first")
        return
    pinned = {n: c for n, c in chans.items()
              if c.get("enabled") and (c.get("provider_route") or {}).get("order")}
    if not pinned:
        r.ok("provider prices", "no channel pins a provider order - nothing to compare")
        return

    def _num(s):
        """Price -> dollars per MILLION tokens, whatever shape the field arrives in.

        🔴 TWO SHAPES, ONE FIELD, AND ONLY ONE OF THEM IS DOCUMENTED. OpenRouter's MCP server
        returns `pricing.prompt` pre-formatted as `"$1.69/M tokens"`; the REST endpoint this
        function calls returns the raw per-TOKEN float `1.69e-06` under the same key. Caught
        2026-08-19 while reading the first warning this check produced - the comparison was
        right (one unit throughout) but the message would have printed "$0.0000/M", which is a
        number a reader would have had to disbelieve before they could act on it. Normalise on
        the way in rather than at each print site.
        """
        m = re.search(r"([0-9]*\.?[0-9]+(?:[eE][-+]?[0-9]+)?)", str(s or ""))
        if not m:
            return None
        v = float(m.group(1))
        # A per-million price is never this small and a per-token price never this large, so the
        # threshold cannot straddle a real value.
        return v * 1e6 if v < 0.001 else v

    drift, checked = [], 0
    for name, c in sorted(pinned.items()):
        # 🔴🔴 THE PIN SERVES EVERY MODEL THE CHANNEL CAN RUN, NOT JUST `model` - R54, and this
        # check FIRED FALSELY the moment `fallback_models` existed. `orglm52` leads with
        # `z-ai/glm-5.2:free`, which has exactly ONE host (decart), while the paid fallback lives
        # on streamlake and novita. Reading the pin against the primary alone, the two paid hosts
        # look like providers that «no longer serve this model» - true of the free variant,
        # irrelevant to the pin, and wrong as a warning.
        #
        # It matters more than a cosmetic misprint. A warning that fires on correct configuration
        # every single run is the false-positive-in-a-safety-gate class this project keeps
        # recording: it teaches the reader to skip the whole line, and THIS line is the one that
        # caught baidu sitting second at 1.9x the price in R48. Union the models, and require a
        # provider to be absent from ALL of them before calling it missing.
        models = [c.get("model") or ""] + list(c.get("fallback_models") or [])
        models = [m for m in models if "/" in m]
        if not models:
            continue
        live, eps_by_model, failed = {}, {}, []
        for model in models:
            url = "https://openrouter.ai/api/v1/models/%s/endpoints" % model
            try:
                req = urllib.request.Request(
                    url, headers={"User-Agent": "model-orchestration/doctor"})
                with urllib.request.urlopen(req, timeout=60) as resp:
                    eps = ((json.loads(resp.read().decode("utf-8")).get("data")
                            or {}).get("endpoints"))
            except Exception as e:                          # noqa: BLE001
                failed.append((model, e))
                continue
            eps_by_model[model] = eps or []
            # Provider slugs in `only`/`order` are lowercase tags; the endpoint list reports a
            # display name and a `tag` like "streamlake/fp8". Match on either, lowercased.
            # First model wins a duplicate tag: `order` is judged against the PRIMARY's prices,
            # which is what a request actually pays when the primary answers.
            for ep in eps_by_model[model]:
                for keyname in ((ep.get("tag") or "").split("/")[0],
                                (ep.get("provider_name") or "")):
                    if keyname:
                        live.setdefault(keyname.strip().lower(), ep)
        if failed and not eps_by_model:
            r.warn("provider prices",
                   "%s: endpoints not reachable for %s (%r)"
                   % (name, ", ".join(m for m, _ in failed), failed[0][1]),
                   "harmless offline; re-run with a network")
            continue
        checked += 1
        order = [str(p).lower() for p in c["provider_route"]["order"]]
        # Presence is a UNION question - a pinned provider is only useless if it serves NONE of
        # the models this channel can run.
        missing = [p for p in order if p not in live]
        if missing:
            drift.append("%s: pinned provider(s) %s no longer serve %s"
                         % (name, ", ".join(missing),
                            "any of %s" % ", ".join(models) if len(models) > 1
                            else "this model"))
        # 🔴🔴 PRICE IS A PER-MODEL QUESTION, AND UNIONING IT PRODUCED TWO FALSE ALARMS IMMEDIATELY.
        # The first version of this R54 fix built ONE provider->endpoint map across every model the
        # channel can run, then compared prices inside it. On orglm52 that put decart's FREE-variant
        # endpoint ($0.0000, discount 0) beside streamlake's PAID one ($0.7252, discount 0.476), and
        # duly reported that `order` was sending requests to a dearer host and that decart carried
        # no discount. Both readings are arithmetically correct and both are meaningless: they
        # compare two different models. A cheaper fix for one false positive that manufactures two
        # is not a fix - it is the same defect with better manners.
        for model in models:
            mlive = {}
            for ep in eps_by_model.get(model, []):
                for keyname in ((ep.get("tag") or "").split("/")[0],
                                (ep.get("provider_name") or "")):
                    if keyname:
                        mlive.setdefault(keyname.strip().lower(), ep)
            usable = [(p, _num((mlive[p].get("pricing") or {}).get("prompt")),
                       (mlive[p].get("pricing") or {}).get("discount"))
                      for p in order if p in mlive]
            usable = [(p, v, d) for p, v, d in usable if v is not None]
            # One provider serving a model says nothing about ordering. That is exactly the free
            # variant's situation - a single host - and it must not be compared with anything.
            if len(usable) < 2:
                continue
            where = " for %s" % model if len(models) > 1 else ""
            first, cheapest = usable[0], min(usable, key=lambda t: t[1])
            if cheapest[0] != first[0]:
                # 🔴 AND EVEN A CORRECT PRICE GAP CAN BE A DELIBERATE CHOICE. On orglm52 the
                # cheapest paid host is decart at 4-BIT while the two ahead of it are 8-bit, so
                # this check's own advice - «reorder cheapest-first» - would make the config worse.
                # A channel may therefore declare WHY its order is not price order. This is kept
                # deliberately weak: the number is still printed, at the same prominence, so the
                # escape hatch buys silence about the ALARM and never about the FACT. A registry
                # that carries advice gets obeyed, so an exemption that hid the figure would become
                # the default way to quiet this check.
                why = (c.get("provider_route") or {}).get("_order_reason")
                msg = ("%s: `order`%s sends requests to %s first at $%.4f/M while %s serves the "
                       "same model at $%.4f/M"
                       % (name, where, first[0], first[1], cheapest[0], cheapest[1]))
                if why:
                    r.ok("provider prices", "%s - declared deliberate: %s" % (msg, why))
                else:
                    drift.append(msg)
            undiscounted = [p for p, _v, d in usable if not d]
            if undiscounted and len(undiscounted) < len(usable):
                drift.append("%s: pinned provider(s) %s carry no discount%s while %d sibling(s) in "
                             "the same pin do"
                             % (name, ", ".join(undiscounted), where,
                                len(usable) - len(undiscounted)))
    if drift:
        r.warn("provider prices", "; ".join(drift),
               "re-read the endpoints and reorder `provider_route.order` cheapest-first in "
               "channels.json. A pin is a snapshot of a price list, not a property of the model - "
               "the notes beside it will keep reading as current long after they are not.")
    elif checked:
        r.ok("provider prices",
             "%d pinned channel(s): each `order` starts with the cheapest reachable provider"
             % checked)


def main():
    ap = argparse.ArgumentParser(description="Check that a review round can actually run here.")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--online", action="store_true",
                    help="also compare each channel's declared effort ladder against the "
                         "vendor's LIVE catalogue. Needs a network and OPENROUTER_API_KEY.")
    a = ap.parse_args()

    r = Report()
    check_python(r)
    have = check_files(r)
    check_compile(r)
    check_registry(r)
    check_registry_pristine(r)
    check_skill_size(r)

    mod = None
    if have:
        try:
            mod = _load_orchestrate()
        except Exception as e:
            r.fail("harness import", repr(e), "orchestrate.py could not be imported")
    # After the import attempt on purpose (R47): with the module in hand the key check uses the
    # harness's own _env_key - the one that warns when a setx-rotated key is masked by a stale
    # process copy - instead of a third private copy of that logic.
    check_key(r, mod)
    if a.online:
        check_effort_ladders_live(r, mod)
        # Both live checks answer the same shape of question - "has the vendor moved under a
        # value we froze into the registry?" - so they run together under one flag. Added R48
        # after a pinned provider order silently became the most expensive route available.
        check_provider_prices_live(r, mod)
    if mod:
        # 🔴 DERIVED FROM CLI_RESOLVERS, NOT TWO LITERALS. Until 2026-08-16 this checked exactly
        # `codex` and `agy`, so `doctor` was silent about hermes (added 08-01) and grokcli (added
        # 08-16) - the tool whose whole job is "tell me what is installed" could not see half the
        # command-line channels. Someone whose Grok Build channel failed every run got a clean
        # bill of health from the one command they would think to run.
        bins = {}
        for kind, resolver in sorted(mod.CLI_RESOLVERS.items()):
            bins[kind] = check_cli(r, mod, kind, resolver, ["--version"])
        codex_b = bins.get("codex")
        # A version string is not a capability. See check_codex_sandbox.
        if codex_b:
            check_codex_sandbox(r, mod, codex_b)
        check_agy_permissions(r, mod)
        # Permissions are only half of what an agy run needs from this machine; the other half is
        # that the tools it shells out to actually exist. See check_agy_grep.
        check_agy_grep(r, mod)
        check_pii_gate(r, mod)

    if a.json:
        print(json.dumps({"worst": r.worst, "checks": r.rows}, ensure_ascii=False, indent=1))
        return min(r.worst, 1)

    tag = {0: "[ ok ]", 1: "[warn]", 2: "[FAIL]"}
    print("model-orchestration doctor")
    print("  skill dir: %s" % HERE)
    # 🔴 UNTIL 1.7.0 NOTHING HERE CARRIED A VERSION. The only version string that shipped was in
    # plugin.json, which sits outside the folder the installer and the manual instructions copy -
    # so "am I on the latest?" was unanswerable on any non-plugin install, and every upgrade began
    # by guessing. Read from a file rather than a constant so a half-copied tree cannot claim to
    # be a release it is not.
    try:
        with open(os.path.join(HERE, "VERSION"), encoding="utf-8") as vf:
            print("  version  : %s" % (vf.read().strip() or "empty VERSION file"))
    except OSError:
        print("  version  : not stamped (a working copy, or an install older than 1.7.0)")
    print("-" * 78)
    for row in r.rows:
        print("%s %-16s %s" % (tag[row["level"]], row["check"], row["detail"]))
        if row["fix"]:
            for line in _wrap(row["fix"], 68):
                print("       -> " + line)
    print("-" * 78)
    dead = [row["check"].split()[0] for row in r.rows
            if row["level"] and row["check"].split()[0] in ("codex", "agy", "spark")]
    # COUNTED FROM THE REGISTRY, never written as a word. This line said "All three channels can
    # run" while seven were configured - a status line asserting a number that another file owns,
    # which is the same defect this doctor exists to catch elsewhere. Degrades to "every channel"
    # rather than guessing if the registry cannot be read, because a wrong number is worse than none.
    try:
        import routing
        n = len([c for c, ch in routing.load_registry()["channels"].items()
                 if ch.get("enabled", True)])
        howmany = "All %d configured channels" % n
    except Exception:
        howmany = "Every configured channel"
    if r.worst == 0:
        print("READY. %s can run." % howmany)
    elif r.worst == 1 and dead:
        print("USABLE WITH GAPS. These channels cannot run: %s - exclude them with --skip, or "
              "fix the arrows above." % ", ".join(sorted(set(dead))))
    elif r.worst == 1:
        print("READY, with housekeeping warnings above. %s can run." % howmany)
    else:
        print("NOT READY. Fix the [FAIL] lines above first.")
    print('  python "%s" --brief BRIEF.md --marker DONE-01 --out reviews --dry-run'
          % os.path.join(HERE, "orchestrate.py"))
    # R58/R86: the daily release check runs from HERE because doctor is the one command every
    # install method tells the user to run (INSTALL.md §After installing). It is stamped
    # (24 h since R136), so this costs a network call at most once a day; the same check runs from the
    # plugin's SessionStart hook and at the end of a real orchestrate round. Anything it emits
    # is a normal print to stdout, ending in the ONE command that applies the update
    # (`update_check.py --apply`); a network failure is silent by design (its docstring).
    try:
        uc = os.path.join(HERE, "update_check.py")
        if os.path.isfile(uc):
            subprocess.call([sys.executable, uc, "--check"])
    except OSError:
        pass
    # Exit code semantics, corrected 2026-07-31. This used to be min(worst, 1), which printed
    # "READY" and then exited 1 - a status line contradicting its own exit code, which is the
    # thing this project keeps saying is worse than no status line at all. It also made a partial
    # install a failure, contradicting the design: running a subset of channels is a SUPPORTED
    # state, not a fault, and a doctor that fails on it teaches people to ignore the doctor.
    #
    #   0  runnable - everything present, or only housekeeping warnings, or some channels absent
    #   1  NOT runnable - a [FAIL] line: a missing file, a script that will not compile, a
    #      registry that will not load. Something no --skip can work around.
    return 0 if r.worst < 2 else 1


def _wrap(s, width):
    out, cur = [], ""
    for w in s.split():
        if len(cur) + len(w) + 1 > width:
            out.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        out.append(cur)
    return out


if __name__ == "__main__":
    sys.exit(main())
