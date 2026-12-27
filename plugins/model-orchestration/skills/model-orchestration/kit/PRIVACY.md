# Privacy

Short version: **this tool has no server, collects nothing, and sends your document to the AI
vendors you choose to run.** That last part is the whole point of it, and it is the part worth
reading carefully.

This document describes `model-orchestration` as published in this repository. If the behaviour and
this text ever disagree, **the code is right and this file is a bug** — please report it.

> This file used to live only in the published repository, with no source in `kit/` where every
> other repository document is authored. It therefore drifted: it described the personal-data gate
> as blocking by default months after that was inverted, and it listed a channel set that had
> since grown. Both are corrected below. A privacy document that overstates its protections is
> worse than one that admits their limits, because people rely on it.

## There is no operator, so there is nothing to collect

There is no backend, no telemetry, no analytics, no crash reporting, no licence check and no
account. The author receives nothing when you run this. Everything happens on your machine and
between your machine and the vendors whose channels you enable, plus these requests the scripts
make themselves:

- **A release check** at most once a day, against GitHub's public tags API (`api.github.com`).
  GitHub sees your IP and the request, not what you review; the User-Agent carries no version.
  `python update_check.py --show-what-would-be-sent` prints it; `MODEL_ORCH_UPDATE_CHECK=0`
  switches it off.
- **A release download**, only from the update commands of a script install: `python
  update_check.py --apply`, or a session start while automatic updates are on
  (`update_check.py --auto-update on`). It fetches this project's release archive from GitHub
  (`github.com/<owner>/<repo>/archive/<commit>.zip`). A plugin install updates through Claude
  Code instead (`claude plugin marketplace update`, then `claude plugin update`).
- **Pages a model asks for.** Some API channels can ask to read a web page during a review; the
  scripts fetch it from your machine, public web addresses only.
- **Cited links.** After a review the citation check requests each web address the answers cite
  (public addresses only), and it may look a Federal Register document number up in that site's
  public API. `--no-citecheck` turns it off.
- **Your OpenRouter credit total.** When a review runs an OpenRouter channel, the scripts read your
  account's credit total before and after the run, with your OpenRouter key, to report what the
  run cost.
- **`doctor.py --online`**, and only with that flag, reads OpenRouter's model list (with your
  OpenRouter key) and its public list of each model's providers.

These requests carry a web address and, to OpenRouter, your key. None of them carries your brief
or an answer, though an address a model chose may hold words from the brief.

The files it writes stay on your machine; none is uploaded anywhere:

- **The run's own output folder:** the answers each channel returned, and the report about them
  (more under "Your data, your machine" below).
- **Working folders under your temp folder.** The command-line reviewers start in a neutral folder
  there or in their own working folder, and when the output folder is inside a project those
  working folders go there too, so a reviewer does not load that project's instruction files; a
  later run removes the ones older than three days. When the output folder's path holds non-ASCII
  letters, a CLI that cannot open such a path works in a copy of its subfolder under your temp
  folder, swept after three days; a brief Kimi reads from a file is deleted from there (and from
  the output folder) as soon as its run ends.
- **Its own files in `~/.claude/`** (the default place): `model-orchestration.local.json` (your
  settings, written only by `orchestrate.py --new-channel` and by `upgrade.py`, which carries your
  edits over), `model-orchestration.accepted.json` (written by `routing.py --accept-settings`),
  `model-orchestration.update-check.json` (the release check's record: when it last checked, the
  installed version and the newest it saw), `model-orchestration.shipped.json` (written by
  `upgrade.py`: the released channel list, to tell your changes from the release's), and
  `model-orchestration.rounds/` and `model-orchestration.quota-state.json`, both described under
  "Your data, your machine" below.
- **`upgrade.py`**, when you run it, copies the folder it replaces to `<folder>.bak.<time>` first;
  when that folder sits in a `skills` folder, the copy goes to a `model-orchestration.backups`
  folder beside the `skills` folder, which keeps the newest three.
- **The update commands, when you run them:** `update_check.py --install-hook` adds one
  SessionStart entry to Claude Code's `~/.claude/settings.json` (`--uninstall-hook` removes
  it); `--auto-update on|off` records your choice - on a script install in
  `model-orchestration.update-check.json`, plus that SessionStart entry when on; on a plugin
  install as the `autoUpdate` field of this marketplace's entry in `settings.json`, the field
  Claude Code's `/plugin` toggle writes. `update_check.py --apply` and `upgrade.py` switch
  automatic updates on unless you decided before. `--apply` unpacks the archives it downloads
  in `~/.claude/model-orchestration.updates/`.
- **Two repair scripts, only when you (or your agent) run them:** `patch_agy_permissions.py`
  edits the Antigravity CLI's own permission file (`~/.gemini/antigravity-cli/settings.json`)
  and `patch_codex_firecrawl.py` adds a tool deny-list to the Codex CLI's `~/.codex/config.toml`;
  each copies the file it changes to a `.bak` file beside it first.

## What DOES leave your machine, and to whom

The purpose of the tool is to send one brief to several independent models, so **the text you pass
to it is transmitted to third parties.** Which ones depends entirely on which channels you run.

Do not take the list below as the current set — channels change most weeks. **`python routing.py`
prints exactly which channels are enabled right now, and `--dry-run` prints each one's data policy
before anything is sent.** Both are free.

| how you reach it | who receives your text |
|---|---|
| `MODEL_API_KEY` | Meta, over HTTPS |
| the Codex CLI | OpenAI, through the CLI you already have installed |
| the Antigravity CLI | Google, through the CLI you already have installed |
| the Grok Build CLI | xAI, through the CLI you already have installed |
| the Claude Code CLI | Anthropic, through the CLI you already have installed, on your claude.ai subscription: `cclopus47` (Claude Opus 4.7, since 1.126.0) runs only when you name it; `cclopus46` ships off |
| the opencode CLI | **opencode, which forwards to the model's provider**: its free models run on opencode Zen, `opencode-go/` models on the OpenCode Go plan; the plan names the channel and its model id before anything is sent |
| `OPENROUTER_API_KEY` | **OpenRouter, which forwards to the model's owner** — which company depends on the channel's model id (Meta, Moonshot, Alibaba, Google, Xiaomi, Z.ai, DeepSeek, xAI and others); the resolved plan names the one that applies before anything is sent |
| `NVIDIA_NIM_API_KEY` | NVIDIA, over HTTPS (its free API endpoint) |
| `GEMINI_API_KEY` | Google, directly through their API |
| `XAI_API_KEY` | xAI, directly through their API |
| ~~`MIMO_API_KEY`~~ | nobody since 1.126.0: its one channel (MiMo v2.5 Pro, retired by Xiaomi) was removed |

Note the OpenRouter row carefully: it is a **reseller**, so enabling one key can route your brief to
any of several separate companies. Which one is decided by the channel's model id, and it is
printed in the plan.

Since 1.121.0 one model can reach up to three of these in one run: MiMo v2.6 Flash, DeepSeek V4.1 Flash and
GLM 5.3 Flash run on the OpenCode Go plan first, then on a free copy (opencode Zen, or NVIDIA), then on a paid
copy through OpenRouter (`ormimo26flash`, `ordeepseekv41flash`, `orglm53flash`) - each step only after the one
before it ended with no answer. The plan prints every step before anything is sent. Since 1.122.0, where the free
step cannot run on a machine (no NVIDIA key, or opencode's free allowance refused that day), the paid copy is the
next step directly.

In 1.122.0-1.122.2 the cheap panel also sent every brief to xAI through OpenRouter where `OPENROUTER_API_KEY` was
set: Grok 4.20 Reasoning (`orgrok420`). Since 1.123.0 a brief goes that way only in a run that names the model
("only grok 4.20", "add grok 4.20", `--only orgrok420`); the plan names it before anything is sent.

Each vendor's own privacy policy and retention rules apply to what you send them. This tool cannot
and does not change them. **Once a brief has been sent it cannot be recalled.** If you enable no
channels, nothing is transmitted.

## Some channels are cheap because of their data terms

Some tiers are discounted, or free, **in exchange for permission to train on what you send**. As
published, the channels on such a tier are: `ornemotron35supervl` (`ornemotron3ultra` until 1.133.0; a free
tier, which on OpenRouter requires the account-level prompt-training setting to be on), and the free
voices through opencode Zen: `ocmimo26flashfree`, `ocnemotron3ultrafree` and the switched-off `ocember11free` (opencode's Zen page, read
2026-10-23: during its free period MiMo's data may be used to improve the model; Nemotron runs on
NVIDIA's trial terms, which log use to improve NVIDIA's products and ask for no personal or
confidential data; Ember's free copy runs on opencode's free terms). Until 2026-12-16 this list also
included five Muse Spark *Contributor* channels (`spark12cont`, `orspark12cont`, `orspark13cont`,
`ocspark12go`, `ocspark13go`), where Meta used prompts for training; Meta retired the Spark Contributor
tier on that date, and their replacement Muse Ember 1.1 runs on the *Standard* tier (not used for
training). The free Spark through the opencode CLI (`ocspark13free`) was on this list too until
opencode dropped it on 2026-10-17; it shipped switched off.

This is not a defect and it is not hidden: each channel's data policy is printed in the plan before
anything is spent — that printout, not the list above, is the current set — and it is the reason
those channels cost almost nothing. If a brief should not be trained on, drop them for that run:

```
--skip ornemotron35supervl ocmimo26flashfree ocnemotron3ultrafree ocember11free
```

Assume retention on those tiers is permanent.

## The relays: wokey.ai and asale.ai (since 1.125.0)

Both are optional and start only where you set their key (`WOKEY_API_KEY`, `ASALE_API_KEY`). Each receives the brief, and when the voice runs as an opencode agent, also the files and tool output the model reads.

- **asale.ai is a peer-to-peer market.** Your request is served through a seller's account, so the seller can see what you send. Treat it as published to a stranger. For that reason the asale channels never read key files (`*.env`, keys, tokens), and the harness removes key-shaped values, including the values of the keys it knows on your machine, from every message it sends to asale; no key variable is passed to that agent.
- Since 1.126.0 the key scrub on the asale channels also knows the keys written inline in your opencode config and in Claude Code's `~/.claude.json` (longest first), so such a key is replaced before anything leaves even where it does not look like a key.
- **wokey.ai** relays to the vendors' APIs at fixed prices; its own terms govern what it keeps.
- The secrets gate applies to both as to every channel: a brief holding a key or a password is not sent.
- To keep a document away from them, run without their keys, or `--skip asale` / `--skip wokey`.

## The premium batch panel (`premium/`)

The optional premium panel is a **separate script** (`premium/premium_panel.py`) and its flows
deserve their own statement, because batch submission is storage, not just transmission:

- `solpro` sends the composed brief to **OpenRouter (a reseller), which forwards it to the
  model's owner** as a batch job. OpenRouter's batch pipeline keeps the job file in cloud object
  storage for **30 days** regardless of other account settings (vendor fact recorded in
  `premium/models_snapshot.json`, with its capture date).
- `gpt55` and `live54` send it to **OpenAI** directly (batch and Flex respectively).
- `gemini31` and `flash` send it to **Google** directly (batch). Web grounding is **off by
  default** on these lanes; Google's terms attach a specific **30-day retention** to grounding —
  if you enable a lane's `search`, that retention applies to what you sent (terms captured
  2026-08-19, noted in the snapshot).
- The **secrets rule is the same as the main tool's and just as absolute**: a private-key block,
  bearer token or labelled secret anywhere in the brief stops the run on **every** lane, with no
  override at any setting.
- The **PII scan on the broker lane is stricter than the main tool's**: structural identifiers
  (ID numbers, SSN-shaped, receipt-shaped, email, phone) **refuse** the OpenRouter lane rather
  than warn — identifiers never go to a reseller. Direct-vendor lanes follow the main tool's
  philosophy: read what you send.
- Nothing is submitted without a call-plan file on disk and an explicit `--ceiling`;
  `--mode dry` transmits nothing to anyone.

## What is blocked from leaving, and what merely warns

Two mechanisms, deliberately unequal:

- **Secrets are blocked outright, with no override.** Anything matching a password, API key, token
  or private-key shape stops the run. There is no flag to force it, at any setting. This is the one
  rule with no escape hatch, because "the user meant to" is indistinguishable from "the user did
  not notice".

- **Personal data warns loudly and is SENT.** 🔴 This is the opposite of what this file used to
  say. ID numbers, case and receipt numbers, national-insurance and social-security numbers, email
  addresses, phone numbers and dates of birth are detected and **reported in one line — how many,
  of which kinds, never a value — and then the run proceeds.** `--warn-pii` lists each one by kind
  and line number; `--strict-pii` makes it a hard stop instead.

  The reason for the inversion, stated plainly because it is a weakening of a protection: the gate
  had a high false-positive rate on exactly the legal and medical documents people bring to a tool
  like this, and a gate that cries wolf teaches you to pass its override by reflex — which disables
  it for the real case. That was measured: in one run, fifteen refused spans were fictional, and
  five genuine ones sat in the same document unnoticed behind the habit of overriding. A warning
  that cannot be switched off is a better instrument than a block with a reflexive bypass. If you
  would rather have the block, `--strict-pii` restores it.

Detection is pattern-based. **It is a seatbelt, not a guarantee.** It will not recognise every
format in every jurisdiction, and it cannot know that an ordinary-looking sentence is confidential.
Read what you are sending.

Separately, the diagnostics file is scrubbed before it is written, because it is designed to be
pasted into a chat or attached to a public issue, and "safe as long as the author remembered" is
not safe.

## Credentials

Where a channel needs an API key it is read from your environment at the moment of the call. Keys
are never written to the output folder, never printed, and never included in a diagnostics file.
The tool does not store, forward or transmit your credentials anywhere except to the vendor that
issued them.

**Never paste a key into a chat with an AI assistant**, including while installing this. A key that
has appeared in a transcript is leaked, and the only correct response is to rotate it. See
`INSTALL.md`.

## Your data, your machine

**Since 1.126.0 a round also writes, on your machine only:** `PROGRESS.md` and `progress.json` in its run folder (which voice answered, runs or failed; updated at every start and end), `READING.md` there when a reader keeps notes, and one small file per round in `~/.claude/model-orchestration.rounds/` (the round's state, folder, project and answer files, so `--rounds` can list them from any folder and clean up a round that was killed; kept a week, `MODEL_ORCH_ROUNDS=off` turns it off). The answer of a model marked never-read goes straight into a hidden `.never-read/` folder of the run folder and is packed there at the end. None of it is sent anywhere.

Delete a run's folder and that run is gone from your side. What a vendor retains is between you and
that vendor; consult their policy.

One file outside the run folders is the harness's own: `~/.claude/model-orchestration.quota-state.json`
(since 1.113.7). A run writes it when opencode's free allowance refused a voice (`provider.quota`),
and rewrites it when a later answer from that group clears the refusal (the group's entry is then
removed). Per group it holds the UTC date and time the refused part of the run began (the round,
its retry or its fallback; never later than the refusal of the channel it names), when the run wrote the entry, the
channel's name and the error type, plus one line saying what the file is - nothing from a brief or
an answer. A refusal from a part of a run that began before 00:00 UTC is not kept. The run creates
the file's folder if it is missing. It never leaves your machine and is not in the kit's folder, so
an update does not touch it. Deleting it is safe: the next run simply tries the free voice again.
`MODEL_ORCH_QUOTA_STATE=off` stops it from being read or written.

## Contact

Questions or a privacy problem with this plugin: open an issue at
https://github.com/igorsaevets/ai-second-opinion/issues, or see `SECURITY.md` for the private
reporting channel if the problem should not be public.
