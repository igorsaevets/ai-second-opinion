# Security

## What this tool sends where

It sends the document you point it at, plus a system-prompt preset, to the vendors behind whichever
channels you have enabled — the plan names them before anything is sent. Nothing else, with one
stated exception: a version check against `api.github.com` at most once a day (the tag list
only; since 1.129.0 no release notes are fetched), carrying no version string and nothing about you beyond
what any HTTP request carries. `python update_check.py --show-what-would-be-sent` prints it
verbatim; `MODEL_ORCH_UPDATE_CHECK=0` switches it off. No telemetry, no analytics, no background
process.

`update_check.py --apply` — only when you run it — downloads the release archive from github.com,
pinned to the commit the GitHub API named for the tag, and refuses it unless it holds one top-level
folder, the skill subtree, every required file, a `VERSION` equal to the tag, and no member that
escapes the folder or is a symlink. No signature is verified: the trust is TLS plus the commit pin,
the same as `git clone`. A plugin install is updated through Claude Code's own `plugin update`.

**Once a payload is sent it cannot be recalled.** It is at every vendor the round reached, under
their retention policies, not yours. Everything below exists because of that one sentence.

## What it refuses to send

**Credentials — no override exists.** Anything shaped like a private key block, a vendor API key,
a labelled `token=` / `password=` / `api_key=` assignment, or a bearer token is refused outright.
There is deliberately no flag to force it. If it is a false positive — a placeholder, a documented
example — rename the variable or redact the value in the document.

**Personal identifiers — detected, counted by kind in one line, and sent by default.** National ID
numbers, case and receipt numbers, SSNs, email addresses, phone numbers, labelled dates of
birth and passport numbers are found and reported before send but the payload IS sent unless
you pass `--strict-pii`, which refuses the round instead. The default is warn-and-send; the
opt-in is refuse. Credentials, above, are always refused; PII is not.

The recommended handling is to tokenize in the **sent copy only** — never edit your source of
record — and tell the model the placeholders are expected. A reviewer never needs real identifiers
to review reasoning.

**The gate reports kind and line number (identifiers: with `--warn-pii` or `--strict-pii`; by
default one line with the count and kinds), never the value.** Printing the matched value would leak
it into the terminal transcript, which is the same mistake one step earlier.

Both the document and the system-prompt file are scanned; a hand-written preset carries a key just
as easily as a brief does. The scan runs under `--dry-run`, so checking is free.

## What it refuses to print

Everything written to the console, `run.log` or `diagnostics.json` passes through a substitution
that replaces secret- and PII-shaped text with a `[REDACTED:KIND]` marker.

This is a substitution, never a truncation, and the distinction is not academic:

> A "masking" expression that kept the first 60 characters of a 48-character key kept **all of
> it**. The output looked masked, because the other half of the same command masked correctly.
> That is how a live API key reached a transcript.

A substitution cannot fail that way — either the pattern matched and the text is gone, or it did
not match and nothing claimed otherwise.

Scrubbing happens in the single logging choke point, not at each call site. That was not the
original design: it was found while testing the crash handler, where an exception whose *message*
contained a key printed it to the console in full, because only the diagnostics *file* was being
scrubbed.

## Never print a key to check it

```
❌  echo $env:MODEL_API_KEY
❌  printenv | grep API
❌  Get-ChildItem Env: | ForEach-Object { $_.Value }
❌  any "masking" transform you wrote yourself

✅  python doctor.py          # reports presence and length, never the value
```

A terminal transcript is written to disk, replayed into AI context, and archived. It is an
exfiltration surface, not a scratchpad. **If a key does appear in one: rotate it, do not scrub the
file.** Scrubbing races whatever is still appending to it, and only rotation makes the leaked
bytes worthless.

## Do not share one API key

A single key is metered against whoever owns it. Shared across a team: one person's card silently
pays for everyone, nobody can be attributed, and revoking it cuts off the whole team at once.

Issue one key per person. If that is not on offer, run the other channels — the harness runs any
subset on purpose.

## Permissions the tool changes

`patch_agy_permissions.py` is the only script that writes outside its own directory, and only to
one file: the Antigravity CLI's settings. It is additive and idempotent, backs up before writing,
supports `--dry-run` and `--revert`, and `doctor.py` re-checks the result on every run.

It also **denies metered crawling tools** that bill per page with no ceiling, and scheduled
monitors that bill with nobody watching. That is why, for the Antigravity CLI, the answer to a
permissions problem is never `--dangerously-skip-permissions` — that flag unlocks those too.

## The Claude Code CLI channel: prompts bypassed until 1.128.0, fenced since 1.129.0

Since 1.129.0 `cclopus46` and `cclopus47` launch `claude -p --permission-mode dontAsk` with only
WebSearch, WebFetch, Read, Grep and Glob pre-approved and Bash, PowerShell, Edit, Write and
NotebookEdit removed, unless you opt in for one run (`--bypass-permissions <name>`, `--all-bypass`).
Until 1.128.0 `cclopus46` launched `claude -p --permission-mode bypassPermissions` — the same mode as
`--dangerously-skip-permissions` — on purpose, every time. A headless run has nobody to answer a
prompt, and in the CLI's default mode the reviewer's web fetches and shell commands were denied
while its JSON still reported success: a review that quietly did less (measured 2026-09-11).

What that mode means on the machine that runs it: every built-in tool — shell, file edits anywhere,
web — and **every MCP server configured in your Claude Code, with its credentials**, run without a
prompt, on a brief that is untrusted input by this document's own rule. Claude Code's own
documentation recommends the mode for isolated containers and VMs only. Three things still hold in
it: your `permissions.deny` rules (a bare tool name removes the tool, a scoped rule such as
`Bash(git push *)` denies the matching call — both measured), your hooks, and the CLI's short list
of actions no mode auto-approves.

So the channel ships **off**. Turning it on — `--only cclopus46` for a round, or `"enabled": true`
in `channels.json` — is the decision, and the plan prints the line before anything runs. To narrow
it, add deny rules to `~/.claude/settings.json`; they apply in every mode. The channel also removes
`ANTHROPIC_API_KEY` and `ANTHROPIC_AUTH_TOKEN` from the child's environment: with either set the
CLI bills that key instead of the claude.ai login, and this channel is subscription-only.

`cclopus47` (Claude Opus 4.7, since 1.126.0) launches the CLI the same way (fenced since 1.129.0, as above). It ships **on but named-only**: no panel or group word starts it, only its own name or «only opus 4.7» / «только опус 4.7» - naming it is the decision, and the plan prints its permission line first. Before it runs, the harness asks `claude auth status`; where the CLI is not signed in with a claude.ai subscription (an API key or a cloud provider), the run stops before anything is sent. The same check now guards `cclopus46`.

## Antigravity reviewers: one fence per run (1.127.0)

Since 1.127.0 every `agy` review run passes its own permission file (`agy --settings`, written into the run's
workspace). It denies the shell unless that channel runs with bypass, and closes every MCP server `agy mcp list`
names that is not a known search or page-reading server - a server it cannot classify is closed, and when the list
cannot be read a fixed list of action servers is. A session file REPLACES the machine-wide list of the same name,
so the run's list also carries the machine-wide deny rules. Why: measured on agy 1.5.20, the machine-wide
`mcp(*)` allow let a reviewer run PowerShell through a Windows-automation MCP server past `deny command(*)`, and
reach GitHub, GitLab, an ads account and a browser holding the user's logins. Under bypass agy ignores a
`command()` deny but honours an `mcp()` one, so the MCP fence holds there too. A process started by a round that
runs the harness again exits 3 before it plans (no round inside a round).

## Permission controls in the published kit (since 1.129.0)

Every CLI reviewer in the published registry ships `bypass_permissions: false`, so by default:

| Reviewer | Default mode (no opt-in) |
|---|---|
| Claude Code (`cclopus46`, `cclopus47`) | `--permission-mode dontAsk`; only WebSearch, WebFetch, Read, Grep and Glob pre-approved; Bash, PowerShell, Edit, Write and NotebookEdit removed |
| Qwen Code (`qwen38maxcli`) | `--approval-mode plan`; only its web fetch and web search pre-approved |
| Codex (`codex`) | `--sandbox read-only` |
| Antigravity (`agy4neon`, `agy4hydrogen`, `agy4carbon`, `agyhelium`) | `--sandbox` with a per-run permission file (below) |
| Grok Build (`grokbuild`) | `--permission-mode dontAsk` with a web-and-read tool list |
| opencode voices, and the relay voices run through opencode | a private opencode server whose per-run config denies every action except read, glob, grep, webfetch and websearch; no `--auto`. An opencode binary without that server mode refuses to run them |
| Kimi CLI (`kimik3free`) | refuses to start: its non-interactive mode approves every tool by the vendor's own default and the harness cannot fence it. The channel also ships disabled |

**1.129.0 to 1.132.0: the first attempt of three kinds ignored this** (found 2026-12-27, fixed in 1.133.0). The round's first dispatch of a Claude Code (`cclopus46`, `cclopus47`), Qwen Code (`qwen38maxcli`) or MiMo CLI (`mimov26pro`, `mimov26flash`) voice did not pass the registry's `false`, so that attempt ran with the CLI's full auto-approve (`--permission-mode bypassPermissions`, `-y`, `--dangerously-skip-permissions`); a retry ran in the mode above. Codex, Antigravity, Grok Build, Kimi CLI and the opencode voices passed it on every dispatch. The selftest now checks that every dispatch of a channel call that takes this switch passes it.

A bypass exists only as an explicit opt-in for one run, `--bypass-permissions <name>` or `--all-bypass`,
and the plan prints it before anything runs. The plugin ships no SessionStart hook; its one hook
(PostToolUse) is a local duplicate-JSON-key check with no network access. The end-of-round update
notice prints the version numbers, one local command and the release page's URL — no text fetched at
run time. The sections below are the history of the bypass switch up to 1.128.0.

## Bypass opt-in for the other CLI channels (R88, v1.63.0)

Since v1.63.0 the other CLI channels — `codex`, `grokbuild` and the agy channels (today `agy4neon`,
`agy4hydrogen`, `agy4carbon`, `agyhelium`) — carry a `bypass_permissions` field in `channels.json`. It shipped **false** at first,
**true** from R114 (2026-09-21) to 1.128.0, and **false** again since 1.129.0 (above); read the live value in `channels.json`, not here. When it is
`true`, or you pass `--bypass-permissions <name>` / `--all-bypass` on the command line, the
channel launches with its vendor's own bypass flag:

| Channel | Kind | Flag added under bypass | Flag replaced |
|---|---|---|---|
| `codex` | codex-cli 0.154.0 | `--dangerously-bypass-approvals-and-sandbox` | `--sandbox read-only` |
| `grokbuild` | grok 1.0.46 | `--permission-mode bypassPermissions`, and since v1.100.0 NO `--tools` allowlist (full toolset + MCP gateway; firecrawl MCP denied by rule; credential files readable - a paid channel, see below) | `--permission-mode dontAsk` + the web-only allowlist |
| `kimik3free` (local; `nvkimik3` removed in 1.126.0) | kimi 2.1.1 | none: `-p` already runs every tool with no prompt (vendor default; `--auto` next to `-p` is refused, so it was dropped in v1.100.1). Since 1.129.0 the harness refuses to start a Kimi CLI reviewer without the opt-in. The safety directive rides every brief, the child env is an allowlist with no other vendor's key, and since v1.107.0 a timeout stops the agent's own commands too | — |
| `agy4neon` / `agy4hydrogen` / `agy4carbon` / `agyhelium` (`agy38flash`, `agy4argon`, `31pro`, `36flash` until 1.128.0) | agy 1.2.2 (Gemini 4: 1.4.7) | `--dangerously-skip-permissions` | `--sandbox` |
| `cclopus46` | claude 2.1.270 | `--permission-mode bypassPermissions` (always on from v1.61.0 to 1.128.0; since 1.129.0 only under the opt-in) | — |
| `cclopus47` (1.126.0) | claude 2.1.331 | `--permission-mode bypassPermissions` (always until 1.128.0; since 1.129.0 only under the opt-in) | — |
| `ocmimo26flashfree`, `ocnemotron3ultrafree`, `ocglm53flashfree`, `ocdeepseekv41flashfree`, `ocember11go`, `ocember11free` | opencode | (until 1.128.0 no field — `opencode run --auto` ran everything; since 1.129.0 the field ships false and the voice runs fenced, above) | — |

Until 1.128.0 `opencode` was excluded: the harness ran `opencode run --auto`, so there was no
per-channel switch. Since 1.129.0 `--auto` is passed only under the opt-in, and since 1.130.1 the safety directive
below rides with it.

**What bypass means on the machine that runs the call.** Every shell command, every file edit
anywhere, every web fetch runs without a prompt. On `agy`, `cclopus46` and, since v1.100.0, `grokbuild`
(through its `search_tool`/`use_tool` gateway; the metered firecrawl server denied), every MCP server
in the user's config runs without a prompt too, with its credentials. On `grokbuild`, `read_file` is
**not** bounded by `--cwd` (measured — it served files out of `~/.grok/skills/` with a neutral cwd
in force), so bypass hands the model this machine's readable files. This is the operator's
decision to trust the reviewer with the mechanical guard OFF, not a permission the tool grants
itself.

**Key and credential files (`.env*`, `~/.ssh`, `~/.gnupg`, `auth.json`, CLI configs).** The owner's
rule since 2026-10-22: a channel whose registry `cost` is `free`, or that carries `contributor: true`
(a training-data tier), may not read them; every other channel may (`channel_may_read_keys` in
`orchestrate.py`). It is ENFORCED only where the CLI has a rule for it: on a Grok channel the
key-file `--deny Read(...)` rules go to a free or contributor channel and to no other, so `grokbuild`
(a subscription) can read them and is told never to copy a key into its reply. A side effect of
those rules, from Grok's own docs: while any Read rule is set, a shell command whose files Grok
cannot tell is refused in an unattended run. The other CLIs carry no key-file rule today, whatever
their cost; until they do, what keeps a free voice out of these files is not a mechanism: in the
kit, the cheap panel's free opencode voice (`ocmimo26flashfree`; `ocember11free` when named; `ocnemotron3ultrafree` ships off) is
not kept out of key files today, and neither is a Kimi Code CLI channel you switch on. Under
`--task` the TASK DIRECTIVE follows the same answer: a free or contributor channel is told never to
open credential files, any other may read one the task needs and never copy a key into a file or its
report. Environment variables are a separate path: Grok's `[shell_environment_policy]` drops
`*KEY*` / `*SECRET*` / `*TOKEN*` names from its shell only when a config sets
`ignore_default_excludes = false` (measured 2026-10-22 on Windows, no sandbox: with no policy its
shell saw all 5 test names; with that one setting the three secret-pattern names were gone). With no
such setting, every Grok channel's shell sees the variables of the shell that started the harness.

**🔴 The `command(*)` shell fence disappears on agy under bypass** (R57, measured in
`patch_agy_permissions.py:71-74`): `--dangerously-skip-permissions` makes agy ignore the
operator's own deny rules for shell commands. `patch_agy_permissions.py` still governs non-bypass
runs and the interactive TUI, but under bypass its allow/deny list is a suggestion — the flag
overrides it. This is why the two agy channels arm a **workdir tripwire** in addition to the
safety-directive prompt: a snapshot of the workdir file list is taken before the call, compared
after, and any file that vanished or was truncated without a matching `BACKUP: <path>` line in the
model's answer is reported as a loud warning in the run's `notes`. The tripwire is a **signal**
after the fact, not a fence.

**The safety-directive prompt.** Every channel run with bypass gets a two-rule safety block
prepended to its brief — an opted-in opencode voice and a relay voice run through opencode since 1.130.1 (until
1.130.0 they got none); the Kimi CLI and Muse Code channels get it on every run:

- **Rule 1 — self-configure before you act.** Declare in the first 2–4 sentences which files or
  paths the model intends to read, write or modify, and which it will not touch. Never modify or
  delete anything under `.claude/`, `.git/`, any `.env`, `~/.ssh/`, `~/.gnupg/`, `~/.codex/`,
  `~/.gemini/`, or anything holding credentials.
- **Rule 2 — deletions are a three-step ritual.** Prefer NOT to delete. If a deletion is
  necessary, all three lines must appear in the reply BEFORE the destructive call actually runs:
  `BACKUP: <src> -> <dst>` (into a timestamped folder under the system TEMP), a `REASONING:`
  block of 2–4 sentences, and finally `DELETED: <path>`. Overwriting or truncating a file counts
  as deleting the pre-existing bytes.

The directive rides in the brief on purpose: measured on every CLI channel here, an instruction
in the brief outweighs one in the persona or system slot (R40, 2/2 vs 0/1). It is **steering, not
enforcement** — a model that ignores the directive gets past every mechanical check except the
agy tripwire.

**Reading order before you turn any of this on.** Run `--dry-run --bypass-permissions <name>`
first — the plan prints the line `[<name>] PERMISSIONS BYPASSED (source: ...)` before anything
runs, and for agy it also prints `+ workdir tripwire ARMED`. If that line is not in the plan, the
flag did not reach the call. Never turn on bypass for a channel reviewing a brief you did not
write yourself: a hostile document can steer a bypassed reviewer's write tools, and both the
safety prompt and the tripwire are documented failures under that threat model — read them and
decide.

## The relay voices run as opencode agents (1.125.0)

Where opencode 2.2.6+ is installed, the wokey.ai / asale.ai voices run through `opencode run --standalone --auto` like the other opencode voices: the model may read files, run commands and call your opencode MCP servers in the run's neutral folder, with permission prompts answered yes. The relay key never reaches opencode: a meter on 127.0.0.1 inside the harness holds it, checks a per-run token opencode presents, keeps the spending ceiling (it answers 402 past it) and records each request. The asale channels additionally get no secret-named variable in their environment and key-shaped values are removed from what they send. To run a relay voice without tools, set `"agent_harness": null` for its channel in your settings file.

## opencode voices cannot use firecrawl's paid tools (1.126.0)

Where your opencode config has a firecrawl MCP server, every opencode voice of the harness - the relay agents included - runs on a private opencode server (`--standalone`) whose permission rules deny firecrawl's tools except `scrape` and `map`: the shared opencode service never reads a run's own config. Your own rules are kept. The cost, measured: about 7 s more per run, and some MCP servers may be absent on that private server (two of ours were). An opencode config the harness cannot read makes the run fail closed instead of starting unguarded.

## Treat model output as untrusted input

A cited URL is model-generated text. `citecheck.py` refuses to fetch non-public hosts (localhost,
private address ranges, and since 1.118.0 every address that is not globally routable, among them
the 100.64.0.0/10 range Tailscale uses, and every `*.ts.net` name, including Tailscale Funnel pages that are public by design) for exactly that reason — and since 1.45.0 every such fetch, including
the model-facing page-fetch tool, connects to the exact address the check vetted (per redirect
hop, TLS validated against the hostname), so a TTL-0 DNS rebinding answer has nothing to rebind.

More generally: models produce real-looking source references for pages that were never opened and
sometimes never existed — measured here at 3 dead URLs out of 11, from a channel that had opened
zero pages, while its conclusions were correct. Verify before you repeat anything a model cited.

## Reporting a vulnerability

Open a [GitHub issue](https://github.com/igorsaevets/ai-second-opinion/issues) for anything already public. For
something that should not be public yet, use
**[Report a vulnerability](https://github.com/igorsaevets/ai-second-opinion/security/advisories/new)**, which
opens a private advisory visible only to the maintainer.

There is no security email. The address on this repository's commits is GitHub's no-reply relay,
which has no mail exchanger — mail to it is not delivered anywhere, and it fails silently. A
reporting channel that quietly discards a vulnerability report is worse than an absent one, so the
private advisory form is the channel.

Please include `diagnostics.json` where relevant — it is scrubbed of keys and personal data by
construction, so it is safe to attach.

## Scope note

This tool has no server, no account system, no database and no network listener. Its attack
surface is: the documents you feed it, the model output it parses, and the local files it writes.
Findings in those areas are in scope.

**In 1.119.0 the free-voice in-round rule operates within the same page-fetch fence as 1.118.0.** The classifier runs locally on the harness state (no new vendor call), the 25-minute window is wall-clock from the primary's start, and no new environment surface or secret is read. The three `ORCH_FREE_INROUND_*` env overrides are optional and carry integer seconds only — not secrets.
