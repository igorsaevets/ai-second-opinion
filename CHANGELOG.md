# Changelog

## 1.133.0 — 2026-12-27

- **Security: the first attempt of a Claude Code, Qwen Code or MiMo CLI voice now honours `bypass_permissions`.** In
  1.129.0 to 1.132.0 the published kit turned the switch off for every CLI reviewer, but only a retry passed it on:
  the first attempt of these three kinds ran with the CLI's full auto-approve (`--permission-mode bypassPermissions`,
  `-y`, `--dangerously-skip-permissions`). Codex, Antigravity, Grok Build, Kimi CLI and the opencode voices were
  not affected. SECURITY.md says so; the selftest now checks every dispatch.
- **Two dead free voices of the cheap panel replaced.** NVIDIA retired DeepSeek V4.1 Flash on its free endpoint (HTTP
  410, end of life 2026-11-16), and Nemotron 3 Ultra's function there answers 404 while OpenRouter's free copy of it is
  down too; 1.132.0 still started both. `nvdeepseekv41flash`, `nvnemotron3ultra` and `ornemotron3ultra` now ship
  switched off and start only by their own names.
- **Nemotron 3.5 Super takes the Nemotron seat**: NVIDIA's free endpoint first (`nvnemotron35supervl`, effort high,
  NVIDIA's documented top; 131072 tokens, its documented cap), OpenRouter's free copy (`ornemotron35supervl`) as its
  fallback - whose web searches bill your OpenRouter key, as before. «немотрон», «nemotron» and «nvidia» are a group
  now, so «only nemotron» in any form keeps that fallback armed. Like every Nemotron channel, its answer is never read
  or printed.
- **DeepSeek V4.1 Flash has no free copy left.** With the OpenCode Go plan its Go voice falls back to the paid
  OpenRouter copy directly (printed PAID, $0.50 cap per review); without the plan the paid copy is the voice, as it
  already was where NVIDIA's copy could not run. `--ask` asks free channels only, so it no longer asks DeepSeek: four
  channels with every key and CLI.
- A plan line read «so they does not hold this PAID copy back»; it reads «they do not» now.
- **DeepSeek V4 Pro and GLM 5.4 on an Alibaba Cloud Token Plan, through Qwen Code** (by name only, like the
  OpenRouter copy): `qcdeepseekv4pro0813` (the 0813 snapshot), `qcdeepseekv4pro` and `qcglm54`, effort max. They run
  where Qwen Code is installed and your Qwen Code settings declare the model; otherwise the plan says why. «only
  deepseek v4 pro» is still one voice: the first ready of the two Token Plan copies, else the paid OpenRouter copy,
  printed PAID, as before. «only glm 5.4» has no other copy.
- **Qwen Code now gets the channel's effort.** It has no `--effort` flag, and earlier releases sent none, so Qwen Code
  used its own default (for these models one tier below max). The harness now writes it as `model.reasoningEffort`
  into the per-run settings file it already used to switch Qwen Code's memory off; if you run Qwen Code with your own
  system settings file, it is left alone and the run log says the effort was not applied.
- Two Qwen Code voices starting at the same moment no longer race on the links to your Qwen Code settings.

## 1.132.0 — 2026-12-24

- **Codex: GPT-6.3 Astra by name; GPT-5.6 Sol retired.** Codex's model catalog lists `gpt-6.3-astra` first (efforts
  low to max) and retired `gpt-5.6-sol` on 2026-12-23 at 20:00 UTC, naming `gpt-6.2-sol` as its upgrade. The `codex`
  channel knows GPT-6.3 Astra now: «codex 6.3 astra», «gpt 6.3 astra», «гпт 6.3 астра» run it, up to `max` (Codex's
  `ultra` and `persistent` modes are not sent). GPT-5.6 Sol is marked retired: its words still plan it, with a
  «retired from Codex» note and a served fallback model. The kit's Codex default is unchanged.
- **Antigravity: Gemini Helium by name.** agy 1.6.3 offers `gemini-helium` (low to xhigh). The new channel
  `agyhelium` runs it at `xhigh` and only when named («gemini helium», «гелий», «helium»); no panel starts it.
  Helium shares Antigravity's «Gemini Models» weekly quota with Neon, Carbon and Hydrogen.
- **Installing from Codex or Antigravity is documented.** README (EN / RU / ZH) and INSTALL.md (Method 1b, the new
  Method 1c) give the commands that install the plugin from this repository: `codex plugin marketplace add
  igorsaevets/ai-second-opinion` + `codex plugin add model-orchestration@review-channels`, and `agy plugin install
  https://github.com/igorsaevets/ai-second-opinion/tree/main/plugins/model-orchestration`. Both were measured on
  2026-12-24 (codex-cli 0.179.0, agy 1.6.3). SKILL.md's `<SKILL_DIR>` table names the folder each one installs into.
- **`mcember11`: Muse Ember 1.1 on a Muse Code subscription**, on the maintainer's machine only; it ships disabled
  in the kit, so a kit panel does not change.
- **1.131.0's Muse Code line corrected.** The Muse Code Spark channels did not «go with Contributor»: they still
  worked and were removed on the maintainer's word. The 1.131.0 entry below, INSTALL.md and TECHNICAL.md say so.

## 1.131.0 — 2026-12-17

- **Muse Spark Contributor is gone; the cheap panel's Meta voice is Muse Ember 1.1.** On 2026-12-16 Meta removed the
  Spark Contributor models: the Model API answers 404 for `muse-spark-1.2-contributor` and `muse-spark-1.3-contributor`,
  and opencode answers 410. OpenRouter still listed both, and a review sent there was answered by the Standard model
  `meta/muse-spark-1.2` / `-1.3` at the Standard price ($1.25 / $4.25 per 1M tokens) without saying so. Every Spark
  Contributor channel is removed. The new voice is Muse Ember 1.1 ($0.07 / $0.35 per 1M tokens, Meta's Standard mode;
  PRIVACY.md has the terms). Its cascade runs the first transport your machine has: `ocember11go` on the OpenCode Go
  plan, `ember11` on a Meta key (`MODEL_API_KEY`), `orember11` on OpenRouter (paid; also the Go voice's fallback, once,
  when the Go plan fails). opencode's free copy `ocember11free` ships off and runs only when named.
- **Fewer Meta voices.** The cheap panel had two Spark Contributor voices; it now has one Ember voice (7 voices in
  all with every channel ready).
- **The Spark words now name Muse Spark 1.1 Standard** (`spark11`, off, $1.25 / $4.25 per 1M tokens, about 18x
  Ember): «только спарк» runs it. No Spark word starts a cheap Meta voice any more.
- **Muse Code Spark channels removed.** `mcspark13` and `mcspark12` ran Muse Spark 1.3 / 1.2 in Standard mode on a Muse
  Code subscription, on the maintainer's machine only (off in the kit). They still worked: they were removed because
  the comparison they existed for (Spark's depth on Muse Code against the direct copies) was no longer needed.
  (Corrected after the release: this line first said they «went with Contributor».) Muse Wonder on Muse Code
  (`mcwonder10cont`) is unchanged and still runs only when named.
- **`--ask` falls back to Ember.** The one-shot `--ask` form and its fallback use the Ember voices where they used the
  Spark ones, and `--ask-channel ember11` runs `ember11`: it used to add that channel's own cascade twins and run the
  free opencode copy instead.
- **Gemini 4 Neon is back in the standard panel only.** Since 1.130.0 the default cheap panel started it; a plain
  «second opinion», «CLI cheap» or `--only cli` now runs no Gemini voice. «только неон», «дешёвая панель, включая
  неон», `--only agy` and `--only gemini` still start it.
- **PRIVACY.md names what the update commands download and write**: `update_check.py --apply` (and a session start
  with automatic updates on) downloads this project's release archive from GitHub; `--install-hook` adds a
  SessionStart entry to `~/.claude/settings.json`; `--auto-update` records your choice; and the two repair scripts,
  `patch_agy_permissions.py` and `patch_codex_firecrawl.py`, edit the Antigravity and Codex CLIs' own settings files,
  each after a backup.
- **The Antigravity page says when a review gets its own permission file**: only from an `agy` that takes
  `--settings`. An older `agy` runs the review under agy's global permission file, which applies to every agy session.
- New selftest suites: `suite_r209_ember`, `suite_r208_neon_not_in_default_cheap`.

## 1.130.1 — 2026-12-10

- **A run log states a permission bypass only when one is on.** Since 1.129.0 Claude Code and Qwen Code run their
  restricted modes unless you opt in, yet every run still logged «permissions BYPASSED (--permission-mode
  bypassPermissions)» and «--yolo auto-approve». The log now names the mode that ran: Claude Code's `dontAsk` with the
  read and web tools pre-approved, Qwen's plan mode; Qwen's note on denied tool calls names the mode that denied them.
- **The plan's `permissions:` block names every run that bypasses**, asked of the same resolver its dispatcher uses: an
  opted-in opencode voice, Kimi CLI or relay voice was missing from it. The attachments line names the reviewers whose
  shell and edit tools are on in this run, instead of «opencode, kimicli always run their shell and edit tools».
- **An opted-in opencode voice, and a relay voice run through opencode, get the safety directive** (do not delete; if a
  deletion is needed: a backup, the reasoning, then the deletion) like every other channel run with a bypass, as
  SECURITY.md says; until 1.130.0 they got none. The kit ships every opencode voice with the opt-in off, so a default
  run is unchanged. The size of what each channel was sent, in its record, now counts the directive where it rides (it
  was left out of a bypassed opencode or Kimi CLI run and out of every Muse Code run).
- New selftest suites: `suite_r204_i13_log_lines`, `suite_r204_i14_opencode_directive`.

## 1.130.0 — 2026-12-09

- **A separate edition for Claude's plugin directory, on the `directory` branch.** The directory judges a plugin
  folder by what its code and text can do, so it gets a reduced build of this same source and version: no hooks, no
  writer of any tool's settings, no per-run options that loosen a reviewer's tool approvals, and two channels fewer
  (the Kimi CLI and Muse Code). This branch, `main`, keeps every feature and is what the scripts and the marketplace
  install. The `directory` branch has its own README and a CI check that fails if such a switch reaches it.

- **Read every answer whole, in a prompt with room for all of them.** `PROGRESS.md` and `HANDOFF.md` print the rule above their lists: a section, a grep or a digest of an answer is not reading it; the prompt that launched the panel after other work, or a large context, does not start reading - it ends, `/compact`, and the next prompt reads; out of room mid-way, the rest waits for the next prompt. The live list is called **TO READ** (it was READ NOW), and the 3s are read last instead of skipped when the room runs out.
- **REPORT.md has a «Money» section**: each channel that reported a cost, the total (a floor, not the bill), the metered channels that came back with no figure, and the OpenRouter key's ledger beside the sum. The registry's `cost` rides into each channel's record as `billing`.
- **A never-read answer is written once, in `.never-read/`.** The end-of-round writer put a second copy into the run folder; `HANDOFF.md` listed it twice, and its never-read line counts the files the folder holds.
- New selftest suite: `suite_r205_i2_reading_and_money`.

## 1.129.1 — 2026-12-08

Docs only. The README, README.ru and INSTALL lines about the Claude Code reviewers still said they run with permission prompts bypassed and linked a SECURITY.md heading that 1.129.0 renamed. They now say what 1.129.0 does (web and read tools only, unless you opt in for one run) and link «Permission controls in the published kit». No code changed.

## 1.129.0 — 2026-12-08

The published kit runs every CLI reviewer without permission bypass, the plugin has no session-start hook, the end-of-round update notice embeds no text fetched at run time, and the Gemini voices follow Google's 2026-11-30 change to Antigravity.

- **No permission bypass by default.** Every CLI reviewer in the published registry ships `bypass_permissions: false`. Claude Code reviewers run `--permission-mode dontAsk` with only WebSearch, WebFetch, Read, Grep and Glob pre-approved and Bash, PowerShell, Edit, Write and NotebookEdit removed; Qwen Code runs `--approval-mode plan` with only its web fetch and web search; Codex keeps `--sandbox read-only`, Antigravity `--sandbox` with a per-run permission file, Grok Build `--permission-mode dontAsk` with a web-and-read tool list. A bypass is an explicit opt-in for one run (`--bypass-permissions <name>` or `--all-bypass`), printed in the plan before anything runs.
- **opencode reviewers are fenced.** opencode voices, the relay voices run through opencode included, run on a private opencode server whose per-run configuration denies every action except read, glob, grep, webfetch and websearch, without `--auto`; an opencode binary without that server mode refuses to run them. Until 1.128.0 they ran `opencode run --auto`.
- **Kimi CLI reviewers are opt-in per run.** The Kimi CLI's non-interactive mode approves every tool by the vendor's own default and the harness cannot fence it, so a Kimi CLI reviewer refuses to start without the per-run opt-in («not started. Opt in per run: ...»). The Kimi CLI channel also ships disabled.
- **No SessionStart hook in the plugin.** The plugin's one hook is the local duplicate-JSON-key check after an edit (PostToolUse); it makes no network request. The update check runs at the end of a real round, at most once a day, and asks GitHub for the tag list only.
- **The update notice embeds no fetched text.** It names the installed and the newer version, one local command and the release page's URL; it no longer quotes release notes fetched at run time. A download happens only on a command you run (`update_check.py --apply`), pinned to the release tag's commit.
- **Task mode**: in the kit an opencode worker is read-only (read, search, web fetch) unless you opt in for the run (`references/tasks.md`).
- **Gemini through Antigravity.** On 2026-11-30 Google withdrew Gemini 4 Argon, Gemini 3.8 Flash, 3.6 Flash and 3.1 Pro from Antigravity, so `agy4argon`, `agy38flash`, `agy36flash` and `agy31pro` are deleted. Gemini 4 Neon (`agy4neon`, xhigh) is the Gemini voice of both panels (the cheap panel's was Gemini 3.8 Flash). Neon needs Google AI Pro or Ultra; where your account does not list it, the voice is not started and the plan says so. Gemini 4 Carbon (`agy4carbon`, high) runs by name ("only gemini 4 carbon", «только карбон»), Hydrogen stays by name. "only gemini 4 cli", "only agy 3.8 flash", "only agy31pro" and a bare "only 3.8 flash" stop with a route error; the OpenRouter copy of Gemini 3.8 Flash runs as "only 3.8 flash api". The standard panel is 13 models: the cheap 9 plus GPT-6.1 Sol, Kimi K3, Qwen 3.8 Max and GLM 5.3.
- **MiMo Code reads an attached file once.** A MiMo Code review (off in the kit) carries an instruction to read each attached file once, and a path-attached brief over 50K gets a warning: the vendor's open issue #2574 describes a re-read loop. `references/mimo-code.md` explains.
- The harness passes the project folder's name to a chat-panel seat (`--project`); the seats are not part of this kit.
- New selftest suites: `suite_r204_i2_directory_permissions`, `suite_r204_i3_opencode_review`, `suite_r204_i4_notice_and_kimi`, `suite_r206_i2_r139_attribution`.

## 1.128.0 — 2026-12-02

Codex runs GPT-6.2 Sol and GPT-6.2 Astra by name, every Codex call asks for the Standard service tier, and a model Codex refuses at the start falls back to one it serves.

- **GPT-6.2 Sol and GPT-6.2 Astra by name**: "only codex 6.2 sol", "only gpt 6.2 astra", «только гпт 6.2 астра» (also «6.2 сол», «6.2 астра») run that model on your Codex CLI, efforts low to max (Ultra is left out). The kit's default Codex model stays GPT-6.1 Sol at xhigh.
- **The bare word "astra" no longer names a model**: there are two Astras (GPT-6 and GPT-6.2), and before this release "only gpt 6.2 astra" ran GPT-6 Astra without saying so. "only astra" and "only codex astra" now stop and say why; say "6.2 astra" or "gpt-6 astra".
- **Every Codex call asks for the Standard service tier** (`-c service_tier="default"`, Codex's own value for explicit Standard routing), and the plan says so. Without it a call took the tier from your Codex settings, which can be Fast (`priority`) - Codex's model list describes Fast as «increased usage».
- **A model Codex refuses at the start falls back to one it serves**: the plan names the fallback («if Codex refuses <model> at the start: <fallback> at <effort>»), and the harness retries once on it, keeping the refused log as `CODEX.progress.refused.log`. GPT-5.5 and GPT-5.4 are marked retired: on a ChatGPT sign-in Codex refuses them («not supported when using Codex with a ChatGPT account»), so naming one prints a NOTE and plans the fallback.
- The selftest probes that run a whole round stub the chat-panel seats too, so a selftest never sends its test brief to a web chat where a seat is enabled. The chat-panel seats themselves are not part of this kit.
- New selftest suites: `suite_r190_i11_codex62`, `suite_r200_gemini_web_seat`, `suite_r202_i2_chat_attach`.

## 1.127.0 — 2026-11-29

Antigravity reviewers are fenced per run, a round can no longer start a round inside itself, and the plugin installs natively in Antigravity.

- **Each Antigravity (agy) review run gets its own permission file** (`agy --settings`): the shell is denied (unless you opted into bypass) and every configured MCP server that is not a search or page-reading one is closed for that run. Before, the machine-wide `mcp(*)` allow let a reviewer reach any MCP server you had added - measured: one ran a PowerShell command through a Windows-automation server past `deny command(*)`. The log names the servers closed for each run.
- **No round inside a round**: a process started by a round (the reviewers see this skill too) that runs the harness again stops with exit code 3 before it plans or spends anything; `--guard`, `--dry-run` and `--help` still work.
- **A native Antigravity plugin**: `agy plugin install https://github.com/igorsaevets/ai-second-opinion/tree/main/plugins/model-orchestration` installs it for the Antigravity App, IDE and `agy` CLI (INSTALL, Method 1b). `agy plugin validate` passes with one warning: Antigravity does not read the Claude Code hooks file.
- **Your interactive agy keeps its shell**: where agy has `--settings`, `patch_agy_permissions.py` no longer adds `deny command(*)` to `~/.gemini/antigravity-cli/settings.json`, `doctor.py` no longer asks for it, and `patch_agy_permissions.py --free-shell` takes back the one an older version added (backup first).
- The README in Simplified Chinese (`README.zh-CN.md`) ships with this release.

## 1.126.0 — 2026-11-28

A model's name now starts that model on the best route you have, you can read the answers that are ready while slow voices still run, and a round stopped from outside cleans up after itself.

- **A model's words start that model, not one route to it.** «only qwen 3.8 max» (and «only qwen») runs Qwen 3.8 Max through the Qwen Code CLI where it is installed and signed in, else wokey.ai, else OpenRouter, and the plan says when the copy it takes is paid. «only gpt 6.1 sol» runs Codex where it is installed, else an asale.ai or wokey.ai copy; «only grok 4.6» runs Grok Build, else the wokey.ai copy; «add grok 4.6» no longer stops. A channel's own name («only codex», «only qwen38max», «only grokbuild», «only codex 6.1 sol») still runs exactly that channel. «standard panel without qwen» drops every Qwen copy; «standard panel without qwen 3.8 max» or «don't use gpt 6.1 sol» now stops and asks you to rephrase - before, another copy of the same model ran in silence.
- **An effort word for Codex**: «codex 5.6 sol xhigh» runs that model at xhigh for this run (low, medium, high, xhigh or max; «ultra» runs max), and the plan prints the effort it will use. After another channel's model the word is no longer dropped in silence: the plan says it is read for Codex only.
- **Gemini 4 in the standard panel is Neon now** (through agy, at xhigh); Gemini 4 Argon runs only by name («only gemini 4 argon», «стандартная панель, включая аргон»). New by name: Gemini 4 Hydrogen; Gemini 4 Carbon ships off. Before a round the harness reads `agy models` (free): a Gemini voice your Google account does not offer is not started, named or not, and the plan says why.
- **Claude Opus 4.7 by name** («only opus 4.7», «только опус 4.7»), through your Claude Code CLI and only on a claude.ai subscription: without that sign-in the run stops before spending and says why. Effort max; like the Opus 4.6 channel it runs with permission prompts bypassed (SECURITY.md).
- **Read the ready answers while the round runs**: each round keeps `PROGRESS.md` and `progress.json` in its folder (answered / running / failed, updated at every start and end); `--progress <folder>` prints it and `--wait <folder>` returns at the next answer, failure or the end. A voice that fails shows FAILED within seconds instead of looking busy.
- **A round stopped from outside cleans up after itself**: a small guard stops the reviewers' CLI processes and interrupts the round's opencode sessions when the harness is killed (Task Manager, `taskkill`, an agent's stop button), and `PROGRESS.md` says STOPPED FROM OUTSIDE. `--rounds` lists this machine's rounds from any folder and cleans up a dead one; the index is one small file per round in `~/.claude/model-orchestration.rounds/`, kept a week (`MODEL_ORCH_ROUNDS=off` turns it off).
- **A never-read answer is hidden from its first byte**: it is written straight into a hidden `.never-read/` folder of the run folder and packed there at the end; the reports no longer print its path.
- **Qwen 3.8 Max on the Qwen Code CLI gets 90 minutes and 100 tool calls** (was 45 minutes and 50 calls): 12 of 21 measured Qwen runs had stopped at the old call cap.
- **Fixes from a real panel**: Kimi K3 on the relays is told its real 1M-token window (Kimi Code CLI had compacted at ~78K and failed); a GLM 5.3 FlashX Legal provider error is no longer reported as a model substitution; the relay meter re-sends a request that never left; the fallback line says «another model» when the copy that takes over runs one.
- **Safer relay and opencode runs**: the asale.ai key scrub also knows the keys written inline in your opencode config and in Claude Code's `~/.claude.json`; an opencode voice whose config has a firecrawl server runs on a private opencode server where firecrawl's tools are denied except scrape and map (about 7 s slower).
- **Removed**: MiMo v2.5 Pro (retired by Xiaomi; `MIMO_API_KEY` is no longer used) and `nvkimik3` (NVIDIA's retired free Kimi K3).
- **README** (on main since 2026-11-20, commit `08c4391`): each panel table names every model's harness and fallback, and the paid relays are left out of it.
- New selftest suites: `suite_r190_i9_voice_words`, `suite_r191_relay_agent_guard`, `suite_r193_read_while_running`, `suite_r193_i2_truth`, `suite_r193_i3_stop_from_outside`, `suite_r194_i2_kimi_relay_agent`, `suite_r195_agy_gemini4`, `suite_r195_meter_order`, `suite_r195_i2_neon_standard`, `suite_r195_i3_one_gemini4`, `suite_r196_k101_bugs`, `suite_r197_i2_kimi_direct_opus_cc`. Older checks that pinned the 1.125.0 routes follow the new ones.

## 1.125.0 — 2026-11-19

The standard panel's big models take the cheapest route your machine has, two paid relays join as that route, and the relay voices work as agents.

- **Each big standard-panel model runs on the first route you have**: GPT-6.1 Sol — Codex, then asale.ai, then wokey.ai; Gemini 4 Argon — agy, then wokey.ai, then asale.ai; Kimi K3 — asale.ai, wokey.ai, OpenRouter; Qwen 3.8 Max — the Qwen Code CLI (where your Qwen Code settings name `qwen3.8-max`), wokey.ai, OpenRouter; GLM 5.3 — wokey.ai, OpenRouter. In the cheap panel Grok 4.6 gets a wokey.ai copy where Grok Build is missing. Without the relay keys these voices keep their 1.124.0 routes (OpenRouter for Kimi, Qwen and GLM), except Qwen 3.8 Max, which now takes the Qwen Code CLI first.
- **wokey.ai and asale.ai relays** (optional keys `WOKEY_API_KEY`, `ASALE_API_KEY`): fixed prices on wokey (4-5x below OpenRouter's for Kimi K3 and Qwen 3.8 Max), a floating market price on asale. **On asale a seller serves the request and can see it**: its channels never read key files, and key-shaped values are removed from what goes there. Their spend is estimated at list price for the per-run ceiling.
- **The relay voices run as opencode agents** where opencode 2.2.6+ is installed (files, shell, your opencode MCP servers), through a meter on 127.0.0.1 that holds the key and keeps the ceiling; else a plain API call. `"agent_harness": null` in your settings keeps the plain call.
- **Panels:** cheap 9 (Hy4 joins, on the OpenCode Go plan; Nemotron 3 Ultra takes OpenRouter's free copy where no NVIDIA key is set), standard 14 = cheap + GPT-6.1 Sol, Gemini 4 Argon, Kimi K3, Qwen 3.8 Max, GLM 5.3. **DeepSeek V4 Pro runs only when named.** GLM 5.3 FlashX Legal joins runs started with `--system legal-research`.
- **A channel you name by its own name wins over another copy of the same model** («add kimik3» runs the OpenRouter copy, marked PAID), and «only glm 5.3» / «only gemini 4 argon» now name the voice.
- **Fewer saved dialogs:** Muse Code runs with `--no-session-log` where it reports usage in its stream; every opencode session of the harness is archived and titled «second-opinion:<channel>». Codex, Qwen Code, Grok Build and agy keep theirs (the harness reads them, or the CLI has no switch) — TROUBLESHOOTING lists each. Nothing is deleted.
- New selftest suites `suite_r189_kit_panels`, `suite_r190_relays`, `suite_r190_i4_relay_agent`, `suite_r190_i7_no_session_log`; older checks that pinned the 1.124.0 panels follow the new ones.

## 1.124.0 — 2026-11-17

GLM 5.3 Flash gets the time a review takes on opencode, and a voice stopped at its time limit before its end marker no longer counts as an answer.

- **GLM 5.3 Flash waits up to 100 minutes on opencode** (`ocglm53flashgo`, `ocglm53flashfree`; was 40), as MiMo v2.6 Flash since 1.122.2. On the maintainer's machine 17 finished Go-plan GLM reviews took a median 16 minutes (90th percentile 26) and 73 at most; a review that needed longer than 40 was cut there and the panel lost the voice.
- **A voice stopped at its time limit before its end marker has no answer, whatever it printed** (opencode and the MiMo CLI). What such a run leaves is mostly the agent's notes between tool calls - in the case that started this, 2 339 bytes and not one line of the review - and from 2000 bytes on it counted as the voice's answer, so no fallback ran. Now the fallback runs (the free copy, then the paid OpenRouter copy) and the voice's file keeps the text. The end marker anywhere in the text counts, so an answer printed before a hang is still the answer. The plan prints the rule under the voice: «stopped at its 100m limit before its end marker = no answer, whatever its size (R186)».
- **The same rule for MiMo v2.6 Flash and DeepSeek V4.1 Flash on opencode** (one code path): where a stopped run of theirs used to keep a long text as its answer, their fallback now runs. **The tail grows:** with the Go plan GLM's worst case is 100 + 100 + 20 = 220 minutes (was 40 + 40 + 20 = 100), as MiMo's; DeepSeek's stays 40 + 61 + 20. A cheap panel waits for its slowest voice. A shorter `timeout` for these channels is one line in your settings file; `--no-fallback` turns every fallback off for a run.
- **Who runs is unchanged**, measured on the build against 1.123.0 on seven simulated machines, a normal and a refused day: every plan starts the same channels, Muse Spark included (both Contributor voices through the OpenCode Go plan where `opencode models` lists it, both OpenRouter copies otherwise). If your settings file turns on `mcspark13` (Muse Spark 1.3 Max through Muse Code), it now runs beside `ocspark13go` instead of taking its seat.
- New selftest suites `suite_r186_glm_timeout_cut` and `suite_r187_sparks_wonder`; checks of R146 И-3, R164 and R179 follow the new Spark 1.3 cascade.

## 1.123.0 — 2026-11-16

Grok 4.20 Reasoning leaves the cheap and standard panels: it runs only when you name it.

- **No paid Grok 4.20 Reasoning on every run.** Since 1.122.0 every cheap and standard panel ran Grok 4.20 Reasoning through OpenRouter on your key (`orgrok420`, ≈ $0.10 a review, at most $2.00); the maintainer switched it off by default as too expensive through OpenRouter. It now starts only when named: "only grok 4.20" / «только грок 4.20» (it alone), "add grok 4.20" / «добавь грок 4.20» (the cheap panel plus it) or `--only orgrok420` - still **paid** (OpenRouter, 2026-11-16: $1.25 / $2.50 per 1M tokens, each web search $0.005). No panel, "all models" or group word starts it; the plan of such a run prints «🔴 grok420voice was NOT started (orgrok420): it starts only when named ...».
- **Who runs**, measured on the build against 1.122.2 on seven simulated machines: the cheap panel 9 → 8 models, the standard panel 15 → 14; "only grok" / «только грок» → Grok Build alone (was Grok Build + the paid Grok 4.20); `--only openrouter` no longer includes Grok 4.20; "CLI only" and `--ask` unchanged.
- **Back into every panel:** `{"channels": {"orgrok420": {"explicit_only": false}}}` in your settings file, then once `python routing.py --accept-settings`.
- The plan no longer prints «grok420voice was NOT started» where the direct xAI copy (`grok420`) carried the voice, and prints the model's words once. Where `grok420` is switched on but `XAI_API_KEY` is missing, the voice no longer moves to the paid OpenRouter copy by itself.

## 1.122.2 — 2026-11-16

A timed-out opencode voice stops working on opencode's side, and MiMo v2.6 Flash gets the time a review takes.

- **A timed-out opencode voice no longer keeps working.** opencode 2.x `run` executes the session in opencode's shared background service, so stopping the `opencode run` process at the voice's timeout left the session working there with its tools: on 2026-11-15 all 6 MiMo reviews on the Go plan timed out at 40 minutes and then finished inside the service, 40-94 minutes after they started; on 2026-11-05 one ran a shell command 20 minutes after its timeout. Now the harness interrupts that session and its sub-agents (`opencode api session.interrupt`) before it reads the run's token totals, so the record's tokens are final, and the record's notes say so. A `--standalone` run (a private server, used when the voice needs its own key or output limit) ends with its server, but opencode keeps its session as suspended and resumes every suspended session the next time an opencode server starts - a service restart, a reboot, hours or days later (anomalyco/opencode #55076; 39 such sessions came back on the maintainer's machine 14 hours to 5 days after their stop and worked 14-104 minutes each). Now that row is deleted (`opencode session delete`) after its totals are read. If either step fails, the record carries a 🔴 warning naming the command to run. Not covered: a command the agent had already started may run to its own end on Windows; stopping the harness itself (Ctrl+C) skips this step.
- **MiMo v2.6 Flash waits up to 100 minutes on opencode** (`ocmimo26flashgo`, `ocmimo26flashfree`; was 40). Through opencode it writes about 33 tokens a second: 10 of 38 finished Go-plan reviews on the maintainer's machine took longer than 40 minutes (37 of the 38 took 7-94 min, one 183), and at 40 minutes the finished answer was thrown away and the paid copy filled the seat. A cheap panel waits for its slowest voice, so a round can now take up to about 100 minutes; when MiMo does not finish in 100 minutes, the free copy and then the paid copy follow (at most 100 + 100 + 20 min). A shorter `timeout` for these channels is one line in your settings file.
- An opencode run's output is decoded with `errors="replace"`: after a stop, a console line in the OEM code page on stderr raised `UnicodeDecodeError` in the reader thread.

## 1.122.1 — 2026-11-16

A Grok model named by its version runs that model alone.

- **"only grok 4.6" runs Grok Build alone** on Grok 4.6, as «только грок 4.6» does; the same for 4.7 and 4.5, in any letter case. In 1.122.0 these English words also started the paid Grok 4.20 Reasoning voice (the plan printed it PAID): the router read "grok 4.6" as the word for every Grok plus a version. Measured against 1.122.0 on two simulated machines and on the maintainer's: "only grok 4.6", "only grok 4.7", "only grok 4.5" 2 → 1; "only grok", «только грок» and "only grok 4.20" unchanged. "do not use grok 4.6" is now refused with an explanation, as «не используй грок 4.6» already was (1.122.0 left out both Grok voices); to leave Grok Build out of a run use `--skip grokbuild`. Not covered: "only xai 4.6" still starts both Grok voices - say "only grok 4.6".

## 1.122.0 — 2026-11-16

Grok 4.20 Reasoning joins the cheap panel as a voice paid on your OpenRouter key, and a voice whose free step cannot run on your machine now goes on to its paid copy instead of being lost.

- **Grok 4.20 Reasoning (xAI) is a cheap-panel voice, PAID on every run** (9 models, was 8): `orgrok420` through OpenRouter on your `OPENROUTER_API_KEY`, ≈ $0.10 a review in our first call ($0.0981 provider-reported: 66,862 tokens in, 3,343 out, 22.8 s), a spending ceiling of $2.00 per review, web search on (xAI's own search through OpenRouter's web plugin, $0.005 a search); $1.25 / $2.50 per 1M (OpenRouter, 2026-11-16). The standard panel is 15 models (was 14). Leave it out with `--skip grok420voice` for one run, or `{"channels": {"orgrok420": {"enabled": false}}}` in your settings file. Without `OPENROUTER_API_KEY` the plan lists it and it ends at once (one more preflight line, nothing spent). The same model through xAI's own API (`grok420`, `XAI_API_KEY`) ships off; switched on, it carries the voice instead (one voice, never both) and ends xAI's search loop after 10 turns (`max_turns`).
- **New and changed words:** "only grok 4.20" / «только грок 4.20» run Grok 4.20 Reasoning alone through OpenRouter (1.121.0: «только грок 4.20» started the direct xAI copy, which ends at once without `XAI_API_KEY`, and "only grok 4.20" was refused). "only grok" / «только грок» / `--only grok` now start two Grok voices, Grok Build (your xAI account or plan) and the paid Grok 4.20 (1.121.0: Grok Build alone); for Grok Build alone say "only grokbuild" or «только грок билд». Known gap (closed in 1.122.1): "only grok 4.6" and "only grok 4.5" start the paid Grok 4.20 too (the plan prints it PAID; "only grok 4.7" did the same); «только грок 4.6» does not.
- **The paid step where the free step cannot run** (closes 1.121.0's known gaps; the owner's order «Go plan → free → paid API»): on a machine with opencode but neither the Go plan nor an NVIDIA key DeepSeek V4.1 Flash is a voice again, through its paid OpenRouter copy (`ordeepseekv41flash`; there the cheap panel is 9, was 7, Grok included; `--only deepseek` and "deepseek flash" run it, 1.121.0 stopped). Where a Go voice's free step cannot run (no NVIDIA key for DeepSeek, or opencode's free allowance refused earlier today), its fallback is the paid copy directly, printed with the skipped step (1.121.0: nothing ran after the Go voice). On a day opencode's free allowance was refused, MiMo v2.6 Flash and GLM 5.3 Flash go on to the next transport — GLM to NVIDIA's free copy with an NVIDIA key, else both to their paid copies (1.121.0: two voices fewer that day; measured without the Go plan: with an NVIDIA key the cheap panel 6 → 9, without one 5 → 9, Grok included). `--skip ormimo26flash orglm53flash ordeepseekv41flash` keeps such a run free. `--ask` is unchanged (5 channels, 4 on such a day; no paid copy, no Grok).
- DeepSeek V4.1 Flash on OpenRouter costs $0.14 / $0.42 per 1M in the catalogue on 2026-11-16 (it was $0.0507 / $0.2028 on 2026-11-15; a call pays the price of the provider OpenRouter routes it to). MiMo v2.6 Flash ($0.14 / $0.28) and GLM 5.3 Flash ($0.0399 / $0.0784) unchanged.
- The README says that DeepSeek V4.1 Flash on the OpenCode Go plan also needs Global under Regions in the workspace's Privacy settings (opencode.ai/docs/go), and INSTALL's two-transport table no longer claims X search for the direct Grok 4.20 copy (it sends `web_search` only).
- New selftest suites `suite_r181_i4_paid_where_free_cannot`, `suite_r182_grok420_cheap`, `suite_r182_i2_grok420_bounds`; R171 (f), R168 И-3 (h) and R168 И-4 (e) re-stated with SUPERSEDED labels, the one-voice-group pin extended with `grok420voice`.

## 1.121.0 — 2026-11-15

GLM 5.3 Flash joins the cheap panel, and three Flash models run on the OpenCode Go plan first, then free, then paid.

- **GLM 5.3 Flash (Z.ai) is a cheap-panel voice** (8 models, was 7): the OpenCode Go plan copy where `opencode models` lists `opencode-go/glm-5.3-flash`, else opencode's free copy, else NVIDIA's free endpoint with `NVIDIA_NIM_API_KEY`, else OpenRouter, paid (`orglm53flash`, $0.0399 / $0.0784 per 1M on 2026-11-15, a $0.50 ceiling per run). "CLI only" 7 (was 5), the standard panel 14 (was 13), "CLI only, standard panel" 9 (was 7). Where opencode has no Go plan, MiMo v2.6 Flash and GLM 5.3 Flash are the two voices on opencode's free daily allowance.
- **The OpenCode Go plan first, then free, then paid** for MiMo v2.6 Flash, DeepSeek V4.1 Flash and GLM 5.3 Flash (the owner's order of 2026-11-15). MiMo and DeepSeek gained their Go copies as the first transport (`ocmimo26flashgo`, `ocdeepseekv41flashgo`; each ready only where `opencode models` lists it). A free voice that ends without an answer is answered once by the paid OpenRouter copy of the same model (1.120.1: the Go copy for MiMo, GLM 5.3 Flash on NVIDIA for DeepSeek). On a Go plan the free copy answers first and the paid copy is the **second link**, printed in the plan («second link: … PAID per call - metered … never a third»): one more step, only in this order and only for one model. Each step runs only after the one before it ran and ended with no answer.
- **New: DeepSeek V4.1 Flash through OpenRouter** (`ordeepseekv41flash`, paid, $0.0507 / $0.2028 per 1M on 2026-11-15, xhigh, a $0.50 ceiling per run): the voice where opencode is missing and there is no NVIDIA key, and the paid step after NVIDIA's free copy.
- **"deepseek flash" / «дипсик флеш» names the DeepSeek V4.1 Flash voice** (new group `deepseekflash`; 1.120.1 refused it), and **"glm 5.3 flash" / «глм 5.3 флеш» names the GLM voice** on the first transport your machine has (new group `glmflash`; 1.120.1 always started opencode's free copy, also where opencode is missing).
- **"CLI only" can reach an API call through a fallback**: DeepSeek's NVIDIA copy, or a paid OpenRouter copy, printed PAID in the plan. Add `--no-fallback` for a run with no fallback and no paid request.
- Known gaps (closed in 1.122.0): on a machine with opencode but neither the Go plan nor an NVIDIA key the cheap panel has no DeepSeek voice (the paid copy stands in only where opencode is missing; name `ordeepseekv41flash` to pay for it), and where the free step cannot run (no NVIDIA key, or the free allowance refused earlier today) nothing runs after a Go voice that ends without an answer.
- The plugin's homepage is https://secondai.net (plugin.json and the marketplace entry; a fork's build keeps its own repository URL), and the marketplace has a description.
- Prices re-read from OpenRouter on 2026-11-15 in the standard panel's table: Kimi K3 $0.192 / $16.00, DeepSeek V4 Pro $0.90 / $1.50, GLM 5.3 $0.084 / $3.60 per 1M (the per-run figures were measured at the earlier prices).
- GLM 5.3 FlashX Legal (it runs only with `--system legal-research`) and Hy4 are in the registry for the maintainer's machine and ship switched off.
- New selftest suites `suite_r180_new_voices`, `suite_r181_go_first`, `suite_r181_i2_second_link`; 24 older checks re-stated in the world each was written for.

## 1.120.1 — 2026-11-13

Four route phrases now name the model they spell, and a Codex pin to GPT-5.6 Sol may run at max.

- **"mimo pro" / «мимо про» names MiMo v2.6 Pro through OpenRouter** (`ormimopro`, paid, ≈ $0.06 a run), as "mimo 2.6 pro" does since 1.119.3. In 1.120.0 "only mimo pro" started the older MiMo v2.5 Pro (`mimo25pro`) and «только мимо про» the free MiMo v2.6 Flash.
- **"mimo flash" / «мимо флеш» names the MiMo v2.6 Flash voice of the cheap panel**: a new group, `mimoflash`, holds exactly that voice's channels, so the run takes the same route as the cheap panel (opencode's free copy where opencode runs). "mimo 2.6 flash" and «мимо 2.6 флеш» too. In 1.120.0 «только мимо флеш» started the paid mimo CLI copy (`mimov26flash`), and "only mimo flash" and "only mimo 2.6 flash" were refused.
- **"glm 5.3 flash" / «глм 5.3 флеш» names GLM 5.3 Flash** (`ocglm53flashfree`, free, through opencode; also "glm-5.3-flash", "glm flash", «глм флеш»). In 1.120.0 it started the paid GLM 5.3 (`orglm53`); "glm 5.3" alone still names GLM 5.3.
- **"codex cli" / «кодекс кли» names Codex alone.** In 1.120.0 the word "cli" there also named the group of CLI agents, so "only codex cli" ran Codex plus every CLI agent of the cheap panel.
- **More words are checked.** A word after a model's name that the registry uses to spell another model now stops the route, as a word after a group word does since 1.119.3, and Cyrillic words after a group word or a channel's name are checked too. So "only glm-5.3 flash" (GLM 5.3 in 1.120.0) and «только квен про» (Qwen 3.8 Max in 1.120.0) are refused; the Latin "only qwen pro" still runs Qwen 3.8 Max.
- **Codex effort ladders follow Codex's own model list.** GPT-5.6 Sol offers low to max (the registry stopped at xhigh), so "only codex 5.6 sol" with `"effort": "max"` in your settings now sends max where 1.120.0 sent xhigh; with the kit's default effort (xhigh) nothing changes. GPT-6 Sol's list lost `none`. Codex's `ultra` (max plus sub-agents Codex starts by itself) is in no list and is never sent. GPT-5.5 and GPT-5.4 are no longer in Codex's list; their pins are kept, unmeasured.
- New selftest suite `suite_r178_route_residuals` (24 checks).

## 1.120.0 — 2026-11-13

Both Muse Spark Contributor voices run in the cheap panel, on the OpenCode Go plan where opencode has it and through OpenRouter elsewhere; without agy no paid Gemini 3.8 Flash starts in its place; an OpenCode Go refusal names what the workspace owner must switch on.

- **Two Spark voices.** Muse Spark 1.2 Contributor and 1.3 Contributor, each on the first route the machine has: the OpenCode Go plan (`ocspark12go`, `ocspark13go`), then a Meta key (1.2 only, `spark12cont`), then OpenRouter (`orspark12cont`, `orspark13cont`; $0.10 / $0.20 per 1M). The cheap panel has 7 voices, «CLI only» 5, the standard panel 13. The README overlay that switched `ocspark12go` on is no longer needed.
- **The Go plan is checked, not assumed.** An `opencode-go/` channel is ready only where `opencode models` lists its model, so opencode without the Go plan no longer takes the Spark voices away from OpenRouter. In «CLI only» such a machine still starts the two Go channels; the plan now says they will fail and how to leave them out (`--skip ocspark12go ocspark13go`).
- **No paid Gemini 3.8 Flash without agy.** `orgemini38flash` (OpenRouter) starts only when named; up to 1.119.3 it took agy's seat by itself.
- **The OpenCode Go Privacy switch.** A Go workspace refuses both Contributor models until an owner or admin turns on «Allow paid endpoints that train on request data» in the OpenCode Console, Settings › Privacy. The refusal is diagnosed with that action, and `REPORT.md` (the channel table) and `HANDOFF.md` print it opposite the refused Spark; DeepSeek's «requires Global regions» refusal on Go is diagnosed the same way. README and INSTALL carry the step.
- New selftest suites `suite_r179_kit_defaults` and `suite_r179_i3_go_owner_action`.

## 1.119.3 — 2026-11-09

A route that named MiMo v2.6 Pro started the retired Gemini 3.1 Pro instead. A model word in a route now names only the model it spells.

- **"pro" and "flash" alone name nothing.** Gemini 3.1 Pro (`agy31pro`) answered to the bare word "pro" and Gemini 3.6 Flash (`agy36flash`) to the bare word "flash". A model's own name counts as naming its channel directly, which starts a channel even when it is off or starts only by name. So in 1.119.2 "cheap panel, including codex and mimo 2.6 pro" ran Gemini 3.1 Pro (off since 1.115.0: agy no longer offers its model on our account) and no MiMo Pro; "only qwen pro" and "only gemini 4 pro" added Gemini 3.1 Pro; "only mimo 2.6 flash" and "only glm 5.3 flash" added Gemini 3.6 Flash (off). Both channels keep their full names ("agy31pro", "gemini-3.1-pro", "3.1 pro"; "agy36flash", "gemini-3.6-flash", "3.6 flash").
- **"mimo 2.6 pro" names MiMo v2.6 Pro through OpenRouter** (`ormimopro`, paid, ≈ $0.06 a run), as «мимо 2.6 про» already did; "mimo v2.6 pro" and "mimo-v2.6-pro" too. "add mimo 2.6 pro" adds it to the cheap panel, "only mimo 2.6 pro" runs it alone. "mimocli", «мимо кли» and "mimo cli v2.6" still name the same model through the mimo CLI (`mimov26pro`, where that CLI is installed). Before, "mimo" was only a group word, and a group word never starts a channel that is off by default, so of the whole group only the free MiMo v2.6 Flash ran.
- **Words after a group word are checked.** A model-looking word after a group word ("mimo", "gemini", ...) that none of the group's channels answers to now stops the route and lists the names the group's channels do answer to, so "only mimo 2.6 flash" and "only gemini 4 pro" are refused. Before, only the words after a channel's own name were checked: words after a group word were dropped and the group's default members ran.
- New selftest suite `suite_r177_route_model_words` (21 checks), with a registry census: a one-word model name of a channel that is off or starts only by name may not be a word of another channel's name, label or model.

Known and unchanged: "qwen pro" runs Qwen 3.8 Max (a short word after a channel's name is let through on purpose), "glm 5.3 flash" runs GLM 5.3 (a word after a model's name is not checked), and Cyrillic words after a group word are not checked.

## 1.119.2 — 2026-11-08

Two fixes on the default path. A Grok tool may now run up to 300 s before the inner watchdog stops the run (90 s cut working web searches), and a free API voice whose request gets no response headers sends that request once more inside the same call (DeepSeek V4.1 Flash on NVIDIA's free endpoint lost 10 of its last 24 reviews that way).

- **Grok's inner watchdog waits 300 s for every tool** (was 90 s since 1.117.0). Measured on the author's machine: 64 Grok web searches, median 58.7 s, the longest 172.3 s, 5 past 90 s; in a 2026-11-09 round the 90 s limit fired as a web search completed (94.6 s) and the whole review was lost under «stayed pending». `GROK_TOOL_SILENCE` is 300 s (`ORCH_GROK_TOOL_SILENCE` still overrides) and `GROK_TOOL_SILENCE_BY_TOOL` (`web_search` 300 s) is a per-tool floor the default never lowers. A tool that completed as the watchdog fired is now recorded as such (`watchdog_raced: true`, «completed as the watchdog fired», its own `diagnose()` entry) instead of as a hang. Suite `suite_r175_grok_tool_limits`.
- **A free API voice re-sends one request that got no response headers.** When the headers of a request do not arrive within 300 s, the same request is sent once more inside the call; the conversation grows only after a successful round, so the copy carries the pages already read. Once per call and only on channels whose `cost` is `free`: a paid request with no headers may still be queued and billed upstream, so paid channels never re-send. Deadline and stall cuts are never re-sent. The record gains `headers_resent` (`after_rounds`, `at_s`, `answered`) and `headers_waits_s`, `retries` counts the re-send, and `diagnose()` gains two entries for `NO RESPONSE HEADERS within` (plain, and after the re-send). A copy that fails too costs at most 300 s more, and 1.119.0's free-voice rule then applies unchanged (silence: no retry, no fallback). Measured: DeepSeek V4.1 Flash on NVIDIA's free endpoint, 24 rounds since 2026-10-31, 11 answered, 10 ended on «no response headers within 300 s» (6 on the first request). A live probe on 2026-11-09 got HTTP 504 from NVIDIA's own gateway after ~302 s for a small and a large request alike, so a longer limit would not help, and in such an hour the copy fails too: the re-send rescues a single dropped request; `headers_resent[].answered` in the records shows how often. Suite `suite_r176_headers_resend`.

## 1.119.1 — 2026-11-02

Latent dispatcher-shape fix found by the first live chat round. `routing.initial_plan` now carries the chat seat's `driver` field from the registry into the plan slot — otherwise the dispatcher could not find the driver script for a seat kind, and `orchestrate.py --panel chat --chat claude` on an enabled chat seat failed with `R173_SEAT_DRIVER_MISSING` before `subprocess.run`. Nothing user-visible changed: chat seats still ship `enabled: false` in the kit and are enabled only through the author's overlay; the fix matters when an operator enables a seat. No chat slot is spent on the failed path (the resolver raises before any subprocess runs), so no live cost ever rode this bug.

- **routing.initial_plan copies `driver` into the plan slot** (one line). The plan slot's field whitelist did not include `driver`, which R173 И-3 added to `channels.json` for chat seat kinds. The R173 И-3 suite exercised `call_chatseat()` directly, bypassing `main()`'s `initial_plan`, so the plan slot's missing field was not caught at the time. One new suite block in `suite_r173_i3_seats_topology` (e) iterates over `claudeaiseat` / `cldesktopseat` / `cgptseat` / `cgptdeskseat` and checks that `initial_plan(reg)` carries each one's `driver` into the plan slot.
- Live-verified on 2026-11-02 by a cheap chat round on Haiku 5.5: driver resolved, subprocess ran, 3,384-byte answer in 42.6 s with `chat_slot_spent: True`, planted false claim refuted with the correct release date and a vendor citation. Selftest in SOURCE after the fix: 2521/2521 PASS (R173 И-4b's 4 added to 1.119.0's 2517).

## 1.119.0 — 2026-11-02

Three source-tree features bundle together. A free voice that fails inside its 25-minute window now retries or falls back inside the same round, not after it. Chat panel seats scaffold ships off by default (overlay flips them on). Overlay channels can carry a `valid_through` date that flips them off automatically.

- **Free-voice IN-ROUND retry+fallback rule** (R172 И-2; operator's rule 2026-10-31). `orchestrate.main` uses `concurrent.futures.wait(FIRST_COMPLETED)` with a nested in-round pool; a free primary's failure is classified by `_classify_free_failure(r, elapsed_s, 1500 s)` into `past_window` / `silence` / `transient` + delay / `quota` / `other`. A known transient (429, 5xx) retries the primary once in-round with a 60 s / 30 s delay bounded by the remaining window; a known refusal (`provider.quota`, `provider.free-limit`) or an unknown-but-real failure dispatches the fallback at once in-round. Silence (clean exit, no error, no answer) and failure past the 25-minute window end the voice without a retry and without a fallback — the operator's rule verbatim «silence or past 25 min: no fallback». The marker `free_inround` on the primary record blocks the after-round AUTO-RETRY and the after-round fallback from re-firing. Paid and subscription voices keep the after-the-round fallback, unchanged. Env overrides for CI and probe worlds: `ORCH_FREE_INROUND_WINDOW` (window seconds), `ORCH_FREE_INROUND_RETRY_429` (429 delay seconds), `ORCH_FREE_INROUND_RETRY_5XX` (5xx delay seconds). The rule was live-verified on a cheap panel on 2026-11-02: 8/8 behaviours matched the expected branch, 0/4 false positives on paid voices. Suite: `suite_r172_i2_free_inround` (29 checks a–k).
- **Chat panel seats scaffold** (R173 И-3). Four new channels — `claudeaiseat` (chatseat, CDP), `cldesktopseat` (uiaseat, UI Automation), `cgptseat` (chatseat), `cgptdeskseat` (uiaseat) — are present in the kit with `distribution: local` and `enabled: false`; an overlay enables them. `--panel chat` refuses to run without `--chat claude|chatgpt|both`. Drivers live in the author's `seats/` directory and are excluded from the kit tree — a chat seat is operated through the author's own browser or desktop app and is not a general-purpose channel. The kill-switch env `R173_SEAT_FORBID_LIVE` leaves `chat_slot_spent: False` so a refusal does not count a chat slot. The chat panel is exempt from the free-voice in-round rule (D5). Suites: `suite_r173_i2_chat_panel_scaffold` (wired), `suite_r173_i3_seats_topology` (a–d3).
- **`valid_through` self-expiry in routing** (R174 И-1). `routing._valid_through_expired(ch, today=None)` returns the ISO date when today > `valid_through` (lexical YYYY-MM-DD compare), None otherwise (shape guard rejects non-string, wrong length, wrong separator, non-digit components). `initial_plan` AND-s expiry into `enabled`, writes `valid_through` + `expired_on` into the plan, and prepends a `why` line naming the date. `default_enabled` is not touched by expiry — a spend-gate can still tell "off by default" from "on but expired". Overlay channels with `valid_through` revert to off automatically the day after the date — the mechanism IS the reminder, no code change, no manual step. Suite: `suite_r174_valid_through` (18 checks a–s).

Panel counts stay at the 1.118.0 numbers (cheap 6, standard 12; `--ask` 4; chat channels off by default). Selftest in SOURCE after this release: 2517/2517 PASS (R174 И-1's 18 + R173 И-3's 8 + R172 И-2's 29 added since 1.118.2).

## 1.118.2 — 2026-11-02

"Second opinion" without a panel name defaults to the cheap panel — the standard panel runs only when explicitly asked for.

- **SKILL.md description no longer says "every external reviewer voice at once"** — the phrase caused AI agents to pass `--panel standard` when a user said "second opinion" without specifying a tier. The description now says "the default (cheap) panel" and carries a 🔴 rule: "second opinion" without a tier/panel name = cheap; NEVER pass `--panel standard` unless the user explicitly asks for it. The same rule is repeated in §0.0 Hard rules and §2.
- **AGENTS.md carries the same rule** for AI agents that read the repository directly.
- **Flag table trimmed**: `--answer-cap`, `--attach`, `--strict-pii` descriptions shortened to fit the new rules within the 5000-token auto-compaction budget.

## 1.118.1 — 2026-11-01

Panel r171i3 review findings (A1–A10): the docs now state the worst case for a cheap round with DeepSeek (142 min, not "past an hour"); the OpenRouter 402 advice matches the vendor's remedy (retry after in-flight requests settle); the Qwen 403 cause text is softened; the page-fetch fence IDNA-normalises the host before the name check (Unicode spellings of `*.ts.net` are caught by the name rule, not only the IP rule); the selftest's fence check covers mapped IPv6, NAT64, 6to4, ULA, loopback, capitals and trailing-dot on every CI leg; the no-key fallback OFF is pinned; Tailscale Funnel pages are mentioned in SECURITY and TECHNICAL; Python floor 3.8→3.9 (aligned to CI); CHANGELOG lists `z.ai`/`зетай`; the suite_r153_i5 label covers glm too.

## 1.118.0 — 2026-11-01

DeepSeek V4.1 Flash on NVIDIA's free key takes Step 5 Preview's seat in the cheap panel, with GLM 5.3 Flash as its fallback; «deepseek» and «glm» become family words; the page-fetch tool stops opening Tailscale addresses; CI is green again.

- **DeepSeek V4.1 Flash replaces Step 5 Preview**, which kept failing real rounds. `nvdeepseekv41flash` runs on NVIDIA's free endpoint (`NVIDIA_NIM_API_KEY`) at effort `max` (NVIDIA accepts none..max; n=3 high against max overlapped, so no depth verdict), `max_tokens` 131072, `timeout` 61m, with the page-fetch tool and no web search. Its fallback is GLM 5.3 Flash on the same key (`nvglm53flash`: off as a voice, effort `max`, 20m), started once after the round when DeepSeek ends with under 2000 bytes of text, a timeout included. Without the key the plan names it and prints the fallback `OFF in this run`. `ocstep5previewnv` / `nvstep5preview` are off and start only by name. Counts on a machine with every key and CLI: cheap 6, standard 12, «CLI only» 3 (2 on a day opencode's free allowance was refused), `--ask` 4 (3).
- **Measured: the seat is slow, so plan for it.** At 20 minutes one live review (~20K tokens of brief and diff) was still reasoning with no answer, hence 61. At 61 minutes the same review's first attempt died silently at 650 s; the automatic retry (the AUTO-RETRY rule, unchanged: the full budget again) answered at 3,556 s of 3,660 with 22 KB and 61,030 reasoning tokens, and opened no page. DeepSeek held that cheap round about 70 minutes. By the rules (not measured), a silent death late in the first attempt, a retry that times out and GLM's turn can hold it past two hours.
- **Family words**: `deepseek` / `дипсик` and `glm` / `глм` / `zai` / `z.ai` / `зетай` are groups over every transport, as `kimi` and `grok` are. «не используй glm» also turns DeepSeek's fallback off; `--only glm` on the cheap panel stops with a route error, because its only startable member there is the paid `orglm53`; `--only deepseek` runs `nvdeepseekv41flash`.
- **The page-fetch fence**: `citecheck._resolve_public` refuses every address that is not `is_global` and every `*.ts.net` name before resolving it. Python calls 100.64.0.0/10, the range Tailscale uses, neither private nor global, so such an address used to pass as public. One function serves the citation check and the page-fetch tool the API reviewers call; a reviewer had fetched a tailnet admin page through it.
- **Two more causes in `diagnose()`**: Qwen Code's «403 Access to model denied» (the account's Token Plan lapsed or its monthly credits are spent: renewing is the owner's step, and re-running the brief on a paid channel is a spending decision, not a repair) and OpenRouter's «would exceed your available credits» (402; tokens generated before the refusal are billed).
- **CI green again** (red on every release since 1.116.0). The Python 3.9 leg runs on `ubuntu-24.04`: setup-python has no 3.9 for Ubuntu 26.04, today's `ubuntu-latest`, so 1.116.0-1.117.2 never ran on 3.9. Three checks had not followed 1.116.0's utf-8 change: two Muse Code environment checks now admit the utf-8 variables, and R138 re-pins the grok bypass prompt (its only change is 1.116.0's utf-8 sentence). SKILL.md is back under its 5,000-token re-attach budget. These were checks lagging the code, not run defects; `python selftest.py` on an installed 1.116.0-1.117.2 printed the same failures. `orchestrate.py` loses the UTF-8 byte-order mark 1.116.0 put before its `#!` line.
- Not in this release: a free voice's fallback still starts only after the whole round.

## 1.117.2 — 2026-10-29

`upgrade.py` guard refinement: refuse only author-form targets (no run-behaviour change).

- 1.117.1 refused any `--to` carrying `.git` — too broad: this machine's `.config/opencode` install itself lives in a git clone (kit-form content from past upgrades) and needs upgrades. The guard now reads the target's `channels.json` and refuses only author-form content (any `prompt_suffix`, or an enabled `distribution: local` channel — the kit ships neither), still naming the `.agents` / `.codex` junctions. Kit-form checkouts upgrade as before.

## 1.117.1 — 2026-10-29

`upgrade.py` refuses a target that resolves to a source checkout (R166 follow-up, no run-behaviour change).

- On this machine `.agents/skills/model-orchestration` and `.codex/...` are NTFS junctions to the author source tree (since 2026-09-30): their text differs, so the old same-folder check passed while `copy_tree` wrote straight through them into the working copy — twice kit-ifying the source (local channels off, prompt suffixes stripped, a stamped `VERSION`). An install never carries `.git`; the guard refuses any `--to` whose real path holds `.git` + `channels.json` (exit 2, nothing written) and names the junctions. The two junctions need no install at all — they read the live source.

## 1.117.0 — 2026-10-29

The inner watchdog (R166): a Grok tool that starts and never finishes stops the run after 90 s of silence instead of the channel timeout.

- `_run_grok` watches Grok's own session record every poll: a tool pending longer than `GROK_TOOL_SILENCE` (90 s, `ORCH_GROK_TOOL_SILENCE` overrides) kills the whole tree at once, with `info["watchdog"]` naming the tool and its age. A turn that already ended keeps the R165 linger grace; a hit channel timeout keeps its `TimeoutExpired`. The 2026-10-26 hang (`run_terminal_command` on a 97 KB pipe no parent drained, 40 min of silence, zero bytes) now costs ~90 s.
- `call_grokcli` reports the stop as failed-with-partial: no answer text, no outfile (an armed fallback may still run it), a `WATCHDOG` warning, Grok's session note plus the stuck tool in the error, `watchdog_tool` / `watchdog_stuck_s` on the record. `diagnose()` names the stalled tool and says a longer timeout would not help.
- Other CLIs unchanged: this harness has no per-tool progress signal for them (their output arrives at exit), so the watch is Grok-session-specific by measurement. `selftest.py` gains `suite_r166_grok_tool_watchdog` (stuck child stopped + tree dead, completing tool untouched, tracker unit, record shape, diagnosis).
- Also in this release: source-tree repair after a kit→source overwrite (local channels, prompt suffixes, maintainer placeholder back in place; see TECHNICAL). No panel changes.

## 1.116.2 — 2026-10-29

Docs follow the registry: the opencode Nemotron copy is gone from every count and table.

- README / README.ru: the cheap panel's CLI-only line-up is 4 models (MiMo, Step 5, Gemini, Grok), «only opencode» no longer names Nemotron, the Nemotron row and fallback notes describe the NVIDIA endpoint only, the free-flash fallback is the paid Go copy (1.116.0), refused-day counts fixed («CLI only» 3). Version headers say 1.116.2.
- TECHNICAL.md gains «What 1.116.0 / 1.116.1 changed in a run» (Go fallbacks, HANDOFF model names, utf-8 everywhere; Nemotron retirement). No run-behaviour change in this release.

## 1.116.1 — 2026-10-29

Retired the opencode Nemotron channel: its model left opencode.

- **`ocnemotron3ultrafree` is off.** `opencode/nemotron-3-ultra-free` is gone from `opencode models` (v2.1.0 lists only `nemotron-3.5-lightning-free` and `nemotron-3.5-super-vl-free`), and `opencode run` answers `Model unavailable` — the id is retired, not quota-spent (the live free ids answer `Free usage limit reached`). Same class as the free Spark (R154). Off, starts by name only; the cascade still seats ONE Nemotron (NVIDIA endpoint, then the OpenRouter twin); the cheap panel still runs 8 voices.
- **Audit 2026-10-29 (live `opencode models` + live `opencode run` probes + NVIDIA `/v1/models`):** free Spark still gone (known since R154); MiMo/DeepSeek/GLM free ids alive; NVIDIA free endpoint still serves `nemotron-3-ultra-550b-a55b`, `stepfun-ai/step-5-preview`, `z-ai/glm-5.3-flash`. No other registry id is stale on opencode.

## 1.116.0 — 2026-10-29

A free opencode voice now falls back to the paid copy on the same channel, and every Python child runs utf-8.

- **A free opencode model's fallback is the paid copy on the SAME channel (OpenCode Go plan)** — OpenRouter only where opencode has no paid copy of the model. Three new fallback-only channels: `ocmimo26flashgo`, `ocdeepseekv41flashgo`, `ocglm53flashgo` (`opencode-go/*`, subscription, off as voices, local-only: the kit has no Go plan). Rewired: MiMo 2.6 Flash Free → its Go copy (was free GLM, briefly paid OpenRouter), DeepSeek V4.1 Flash Free → its Go copy (new), GLM 5.3 Flash Free → its Go copy (new). The old free→free fallback never fired on `provider.quota` (one shared allowance, refused together); the Go copies carry no `quota_group`, so they survive it. One fallback, never a chain; cascade order untouched; the cheap panel still seats 8 voices.
- **HANDOFF.md names the models when a fallback fires**, not just the channels: `` `X` (modelA) answered for `Y` (modelB) ``.
- **Every Python child inherits utf-8** (2026-10-26 grok 4.6 hang 943ca270: cp1251 + non-ASCII print in a PDF script → `UnicodeEncodeError` → pipe deadlock → 40m TIMEOUT): `PYTHONIOENCODING=utf-8` + `PYTHONUTF8=1` + `PYTHONUNBUFFERED=1` set process-wide and in every CLI child env (grok, codex, opencode, kimi, musecode, posix), plus a one-line `NO_REPO` preamble (temp `.py` file over multiline `python -c`, `pdftotext -layout` first). Adjudication 2026-10-29: the trigger byte was `é` on G-1055 p.7 — the curly quotes and bullets printed earlier encode fine on cp1251; the exception alone never explained 40 minutes of silence, the parent never drained the pipe (~11 KB before the crash point, ~97 KB total). Residual, not in this release: no inner watchdog on a silent shell tool yet.

## 1.115.2 — 2026-10-24

What the cheap panel found in 1.115.1: the reading list still sent you to Nemotron's answer, and the free-allowance memory kept the wrong second.

- **`HANDOFF.md` no longer counts Nemotron's answer among the files to read.** 1.115.1 marked every Nemotron channel `never_read` for `--ask`, but a panel's reading list still counted that file in its totals, and its ready-to-paste resume block said «read every file». The file is still listed (it is on disk), with `never` in the `read` column, and is left out of every count, the resume block and the launch log's `Handoff:` line; when Nemotron's own fallback answers for it, the fallback line says not to open that file either.
- **An answer clears a refusal recorded in the second its run began.** The state file keeps `recorded` in whole seconds, and 1.115.1 kept a refusal written up to a second before the answering run began for the rest of the UTC day; within that second it now clears (one more start at worst).
- **The skip reason names the right voice and time.** With two voices of the group refused in different parts of a run, the state file named the first by name with the later time; it now names the voice whose part of the run set the time, and the reason says «in a part of a run (the round, its retry or its fallback) that began at». 1.115.1's «never later than the refusal» held for that voice only.
- **Each write of the state file uses its own temporary file**, so two runs ending at the same moment no longer write through one shared `<file>.tmp` (there is still no lock).
- **The `provider.quota` hint and the README no longer quote opencode's FAQ figure** («200 requests/day»): opencode removed it on 2026-10-21. Our own measurement stands, and the allowance can change.

## 1.115.1 — 2026-10-24

The free voices' daily-allowance memory, fixed at its edges, and `--ask` without Nemotron's answer in your session.

- **A run that crosses 00:00 UTC no longer costs the free voice the next day.** A refusal of opencode's free allowance is now stamped with the start of the part of the run it came in (the round, its retry or its fallback), never later than the refusal; one from a part that began before 00:00 UTC is not kept, since the allowance has reset by then. Until 1.115.0 a refusal at 23:58 UTC written at 00:04 kept MiMo v2.6 Flash out the whole next day.
- **One run no longer clears another run's newer refusal.** The state file now records when each refusal was written (`recorded`), and an answer from the group clears only a refusal written before its own run began.
- **The messages say what really happened.** The state file's folder is created when missing, and every `QUOTA:` line and note says whether the refusal was remembered, cleared or could not be cleared (naming the file to delete); until 1.115.0 they promised a skip the run had not written. Every refused voice gets the note, not only the first; the last minute before 00:00 UTC reads «under 1 min», not «0 h 00 min».
- **No other channel falls back into a group refused in the same run, and a refused call is not auto-retried.**
- **`python routing.py` shows today's `[skip]` too**, as a run does.
- **`--ask` names whom it really asks.** The line «--ask goes to N channel(s)» is read off the final plan: on a refused day it no longer counts the skipped MiMo Flash or a twin that does not start, and «not started:» says why.
- **`--ask` no longer prints Nemotron's answer into your session.** `channels.json` marks every Nemotron channel `never_read` (run it, never read its answer); `--ask` still runs it and prints one line with its answer file instead.
- Docs: naming a channel on a refused day means its name, an alias, its model id or a `--set` pin (a group word such as "only opencode" does not); PRIVACY describes the state file as it is now; TROUBLESHOOTING says the allowance is counted per network address. On a refused day the cheap panel runs 5 models, the standard one 11, «CLI only» 4 (on a machine with every key and CLI); the README names StepFun's Step among the models.

## 1.115.0 — 2026-10-24

Gemini 4 Argon on the standard panel, Gemini 3.1 Pro off, and «don't use openrouter» that leaves out all of OpenRouter.

- **Gemini 4 Argon joins the standard panel** (`agy4argon`): Google's Gemini 4 Argon through the agy CLI at effort `high`, the top of the low / medium / high agy 1.4.7 offers for it (`xhigh` and `max` exit 1). The cheap panel, the default, does not run it. "gemini 4 cli", «gemini 4 аргон» or `agy4argon` start it alone.
- **What Argon costs:** no money by itself, but on a Google AI Pro plan it has its own weekly limit, and one review of ours used 22% of it (n=1: a release brief with seven attachments, 17.5 minutes) — about four standard runs a week. Past the limit agy spends AI credits if its «Use AI Credits» setting is on. `--skip agy4argon` leaves it out (README, the standard panel).
- **`agy31pro` (Gemini 3.1 Pro) is off.** agy 1.4.7 no longer offered `gemini-3.1-pro` on our Google AI Pro account (2026-10-24, «not recognized as a known model»); naming it still starts it, and where the model is gone agy refuses at the start in seconds.
- **"don't use openrouter" / `--skip openrouter` now leaves out the OpenRouter Spark too.** `orspark12cont` (Muse Spark 1.2 Contributor on OpenRouter, the kit's Spark without a Meta key) was outside the `openrouter` group since 1.113.8, so those words still ran it on your OpenRouter key. A selftest now checks that the group holds every OpenRouter channel.
- **The update check is once a day:** README, PRIVACY and SECURITY said «at most once a week»; the code checks at most every 24 hours, as INSTALL says.
- On a machine with every key and CLI the cheap panel stays 6 models, the standard panel is 12 (was 11), «CLI only» 5, «CLI only, standard panel» 7 (was 6); `python routing.py` prints yours. Without the agy CLI the standard plan still lists `agy4argon`, which fails at dispatch with «binary not found»; Argon has no other transport in the kit.
- The two fixes above came from Gemini 4 Argon's first review (of the 1.113.8 release brief); it refuted the brief's planted false claim, as the six voices before it did.

## 1.114.0 — 2026-10-24

Free NVIDIA voices, a paid MiMo Flash only where opencode is missing, and timeouts that hold.

- **Step 5 Preview joins the cheap panel, free on NVIDIA's endpoint.** With opencode and an `NVIDIA_NIM_API_KEY` it runs as an opencode agent (`ocstep5previewnv`), without opencode as an API call (`nvstep5preview`); one voice either way. The key is free (build.nvidia.com; INSTALL.md, «NVIDIA»). Without it the plan says «NVIDIA_NIM_API_KEY not set (a free key: build.nvidia.com)» and the voice ends at once, spending nothing.
- **Nemotron 3 Ultra runs first on NVIDIA's free API** (`nvnemotron3ultra`) when the key is set, then through opencode (`ocnemotron3ultrafree`), then OpenRouter's free copy on the standard panel.
- **MiMo v2.6 Flash without opencode: a PAID OpenRouter copy** (`ormimo26flash`, $0.14 / $0.28 per 1M tokens, about $0.006 a review; its first live call took 1.9 s and $0.0003). The plan marks it PAID. It is `twin_only`: where opencode is installed it never takes the voice, not when you skip the free copy, not with `--only openrouter` or "without opencode", not on a day the free allowance is spent; name it to pay for it. Until 1.113.9 a machine without opencode lost this voice.
- **The plan names what is missing.** A group with no member that can run here lists each member's gap («opencode CLI not found», a key with its hint) instead of «its key or CLI is missing».
- **An API voice's `timeout` bounds the whole call**, inside the read (headers within 300 s, the per-read limit re-armed to the time left, a 300 s stall limit on NVIDIA); a cut answer is kept as partial and never retried automatically. On 1.113.8 one read ran 60 minutes under a 20-minute timeout.
- **A CLI agent's `timeout` stops its whole process tree** (opencode, mimo, Claude Code). Until 1.113.9 only the launcher (`opencode.CMD` on Windows) was stopped: in our free panel on 2026-10-24 a Step 5 agent held the round 3,980 s against its 1,200 s timeout.
- **opencode on NVIDIA**: opencode reads `NVIDIA_API_KEY`; the tool copies your `NVIDIA_NIM_API_KEY` into that name in the opencode process only, and the plan's billing line names opencode's own `nvidia` provider and the key.
- On a machine with every key and CLI the cheap panel is 6 models (was 5), the standard panel 11 (was 10), «CLI only» 5 (was 4); `python routing.py` prints yours. `nvglm53flash` (GLM 5.3 Flash on NVIDIA's free API) ships off, after the opencode GLM in its group.

## 1.113.9 — 2026-10-23

What a six-model panel found in 1.113.8's notes and README, each claim checked against the shipped code and registry.

- **run.log and diagnostics.json name no home folder.** It is written as `~` in both; the console keeps the real path. In 1.113.8 a run's diagnostics.json held your user name in every path under your home folder. Paths outside it (the brief, `--out`, attachments) are kept, and the README now says to glance at them before a public bug report.
- **The builder refuses a `distribution: kit` channel that is off** (`package.py`, before it removes anything). Until 1.113.8 it switched such a channel back on, so an owner's «off» could ship on, with only a selftest in front of it. Its `local` line now says «a key, a plan or a CLI», not «a vendor key».
- **MiniMax M3.1 Flash through opencode:** `ocminimax31flashgo` runs `opencode-go/minimax-m3.1-flash` on an OpenCode Go plan (it answered a live check on 2026-10-23); `ocminimax31flashfree` is retired, because opencode lists no free MiniMax since 2026-10-23. Both ship off, as before.
- **README:** the cheap panel's price is what we measured (on the OpenRouter key only Muse Spark is paid, and only without a Meta key: $0.002 in our first run, each web search extra), not the $0.06 of the MiMo Pro voice that 1.113.8 switched off; the harness never SENDS a key or a password, while a CLI agent opens files by itself (SECURITY.md); prices carry their dates; OpenRouter's search is Exa only where a channel names it; the direct vendor keys reach other versions than the panels; a provider you add to opencode bills per call; «actually opened» holds where the channel reports it.
- **PRIVACY.md and the README's `--skip` line** add the two free opencode voices, `ocmimo26flashfree` and `ocnemotron3ultrafree`: opencode's Zen page (read 2026-10-23) says MiMo's data may be used to improve the model during its free period, and Nemotron runs on NVIDIA's trial terms.
- **Corrections to 1.113.8's notes.** «An API channel that opens pages stops at its timeout» holds for the pages it opens; one API read is not bounded by the `timeout` yet (in the panel on 1.113.8 one read ran 60 minutes under a 20-minute timeout), and a deadline inside the read is planned. «The kit's Nemotron voice is unchanged (`ocnemotron3ultrafree`; `ornemotron3ultra` without opencode)»: without opencode, `ornemotron3ultra` runs on the standard panel only. The MiniMax channels it announced as needing «a key or a plan beyond the kit's OpenRouter one»: the free one needed neither, and it is gone (above).
- **Selftest.** New suite `suite_r160_i4_home_scrub`; `suite_r160_kit_defaults` (f) (g) test the builder's refusal; the R163 MiniMax mechanics run on a fixture.

## 1.113.8 — 2026-10-23

The owner's choices for the kit's default panel, and everything that ran on the author's machine first since 1.113.7.

- **The cheap panel is 5 models (was 6), the standard panel 10 (was 11).** Grok Build plans Grok 4.6 (was 4.7: the same CLI, subscription and `xhigh` ceiling). MiMo v2.6 Pro is off by default (`ormimopro` on OpenRouter, and `mimov26pro` through the mimo CLI): in the cheap panel it was almost all of the ~$0.06 a run and the slowest voice (median 14 minutes), and on the author's machine one round of the mimo CLI agent read 208K input tokens plus 6.03M cached ones. To keep it: `--only ormimopro` for one run, or `{ "channels": { "ormimopro": { "enabled": true } } }` in your settings file. «CLI only» stays 4, «only opencode» 2, `--ask` 3.
- **The Spark voice is Muse Spark 1.2 Contributor**: `spark12cont` on a Meta key, otherwise `orspark12cont` on OpenRouter ($0.10 / $0.20 per 1M tokens, the price of the 1.3 Contributor; on OpenRouter since 2026-08-21, no end date). Spark 1.3 Contributor (`spark13cont`, `orspark13cont`, the Go-plan `ocspark13go`) is off and starts when you name it; on an OpenCode Go plan the Spark channel to switch on is now `ocspark12go`.
- **Found and fixed before this release:** `package.py` switches a channel with `distribution: kit` that is off back ON when it builds the kit. The unreleased source had switched the OpenRouter Spark 1.3 Contributor off that way, and a real build turned it on again: this kit's cheap panel would have run 7 voices, two of them Spark and one of those two paid. A channel meant to be off in the kit now carries `distribution: both` (`ormimopro`, `orspark13cont`), and a selftest refuses any `kit` channel that is off.
- **Key and credential files (the owner's rule of 2026-10-22).** A channel whose cost is free, or that is a training-data (contributor) tier, may not read `.env*`, `~/.ssh`, `~/.gnupg`, `auth.json` or CLI configs; every other channel may. For your Grok Build this is a change: `grokbuild` (a subscription) no longer gets the key-file deny rules, so it may read such a file when a task needs it, and it is told never to copy a key into its reply. Those rules also made Grok refuse a shell command whose files it could not tell (9 of 1,125 shell calls on the author's machine); `grokbuild` no longer carries those rules. Under `--task` the directive follows the same rule. Grok's shell sees the environment variables of the shell that started the tool unless your Grok config sets a policy (SECURITY.md). **Not done yet:** only Grok has rules for this, so the cheap panel's free opencode voices (`ocmimo26flashfree`, `ocnemotron3ultrafree`) and a Kimi Code CLI channel you switch on are not kept out of key files today.
- **opencode channels say how they bill.** The plan, the preflight, the call log and the `--ask` header name the provider's billing: opencode Zen «free model», the OpenCode Go plan, «PAID per call (cost metered)» with the provider's name for a provider your own opencode config adds, or «billing UNKNOWN». 1.113.7 printed «free model, no API key» for every opencode channel, so a paid provider you added was called free. A channel your settings file adds prints a block of 2-4 lines instead of one plan line per field (on the author's machine, with his added channels, the cheap plan went from 342 lines to 188).
- **Grok: an answer is no longer lost after its turn ended.** When Grok's session says the turn ended but the `grok` process stays alive, the tool stops it 30 s later and keeps the answer (from its output, else from Grok's own session record); the note says `LINGERED` (1 of 456 Grok runs on the author's machine). An HTTP 402 from xAI now reads `GROK SUBSCRIPTION LIMIT` (the subscription's usage is used up - not the brief, not the tool), a refusal says who refused, and each run records the Grok CLI's version.
- **An API channel that opens pages stops at its timeout.** Its `timeout` worked as an idle limit, so one channel ran 75 minutes under a 20-minute timeout; now it opens no page after the `timeout` and answers from what it read (`time_stopped` in the record).
- **Muse Code.** Every Muse Code call passes `--contributor-mode` from the channel's model id: with contributor mode on in Muse Code's own settings, a request for the Standard `muse-spark-1.3` was answered by the Contributor model (measured 2026-10-22). New Muse Code channels for Spark 1.3 (`mcspark13`, fallback `mcspark12`) and Wonder Standard (`mcwonder10`) ship off; «muse code» / `musecode` is a group word. The kit's Wonder seat is still `mcwonder10cont`, by name.
- **New channels that ship off** (they need a key or a plan beyond the kit's OpenRouter one): Nemotron 3 Ultra on NVIDIA's own free endpoint (`nvnemotron3ultra`, with the OpenRouter `:free` copy as its fallback), Step 5 Preview (`nvstep5preview`, `ocstep5previewgo`) and MiniMax M3.1 Flash through opencode (`ocminimax31flashgo`, `ocminimax31flashfree`); the plan says when a channel is the same model as another one over another transport. The kit's Nemotron voice is unchanged (`ocnemotron3ultrafree`; `ornemotron3ultra` without opencode).
- **Docs (EN + RU).** README «You say» rows, the panel tables and totals, INSTALL (`--ask`, OpenRouter, Muse Code), PRIVACY, SECURITY, TECHNICAL («What 1.113.8 changed in a run»), TROUBLESHOOTING («A Grok run says GROK SUBSCRIPTION LIMIT»).
- **Selftest.** New suites `suite_r158_i2_opencode_billing`, `suite_r162_nemotron_nvidia`, `suite_r163_step5_minimax_chain`, `suite_r163_i3_hotfix`, `suite_r164_muse_spark`, `suite_r165_grok_turn_ended`, `suite_r165_i2_task_keys`, `suite_keys_read_policy` and `suite_r160_kit_defaults`.

## 1.113.7 — 2026-10-19

From the free voices' HTTP 429s of 2026-10-18 and the panel that studied them.

- **One free voice of opencode's shared allowance, one fallback.** opencode's free MiMo v2.6 Flash, GLM 5.3 Flash and DeepSeek V4.1 Flash behave as ONE daily allowance of requests per network address (measured 2026-10-18/19: five free models were refused together, two of them never used from that machine, and the four probed again after 00:00 UTC answered). 1.113.6 started three of them in every cheap panel; on 2026-10-18 they had spent the allowance by 08:25Z and every round died with `provider.quota` until midnight. The cheap panel now starts MiMo v2.6 Flash only. GLM 5.3 Flash (`ocglm53flashfree`) is its run-time fallback: once, after the round, when MiMo ends without an answer, and nothing runs after it. DeepSeek V4.1 Flash (`ocdeepseekv41flashfree`) starts only when named. The cheap panel is 6 models (was 8), «CLI only» 4 (was 6), the standard panel 11 (was 13).
- **No fallback into the same allowance; a refused allowance is skipped until 00:00 UTC.** After a `provider.quota` from a channel of the group no fallback of the group starts (it would be refused too). The refusal's UTC date is written to `~/.claude/model-orchestration.quota-state.json` (this machine's, outside the kit folder, safe to delete - PRIVACY.md); every later run that UTC day, `--ask` included, prints `[skip]` for the group's channels with the hours left, unless you name the channel; an answer from the group clears the date. `MODEL_ORCH_QUOTA_STATE` moves the file (`off`: never read or written). New registry field `quota_group`.
- **The `provider.quota` hint no longer blames «every free user».** It said the free quota is «shared by every free user, so it runs out in bursts whatever your brief holds» - never measured, and false: the allowance is per network address, and the machine's own runs had spent it (395 model requests before the first refusal on 2026-10-18). It now says what was measured, quotes opencode's FAQ («200 requests/day»), names the free models measured outside the allowance (nemotron-3-ultra-free, beam-free, longcat-2.5-preview-free) and says that every run from your network spends it.
- **Nemotron 3 Ultra through opencode carries the same reading note as through OpenRouter.** `ocnemotron3ultrafree` now has `ornemotron3ultra`'s `reading_note`, and `read_order` 3 instead of 1: the note follows the model, not one channel name.
- **Docs (EN + RU).** README «You say» rows and panel tables, INSTALL's opencode section, PRIVACY (the state file), TECHNICAL (the mechanism), TROUBLESHOOTING («A free opencode voice shows `[skip]`»).

## 1.113.6 — 2026-10-18

From the panel on 1.113.5 (eight voices, six complete answers) and from Anthropic's plugin directory.

- **agy's grounding retry has to deliver.** When Gemini's first answer opened no page, the harness asks once more; the second answer now replaces the first only when it opened a page AND delivered a review (text, not the plan, the end marker on its last line). Otherwise the first answer is kept, the run is marked failed, and the record says «RE-RUN OPENED N SOURCE(S) BUT DID NOT DELIVER A REVIEW» with the reason. A first-attempt file that cannot be moved aside (Windows: another process holds it) is copied instead; the attempt files listed are only this call's; a won retry's own `.retry.md` is named as the answer's copy.
- **opencode answers are graded by the root session and by the part after the last error.** Both readers of opencode's own store walk up to the stream's root session, so a sub-agent's session no longer stands for the run. When opencode reports an error and then recovers, the stream is split at the LAST error frame: with nothing before it the run is ok as in 1.113.5; with text before it (a draft that was cut), the run is ok only when the part after the error is complete on its own (no refusal, the end marker on its last line), and the note names both lengths. An exit code other than 0 with no error frame and a complete answer stays ok, now with a ⚠ note and opencode's own verdict.
- **HANDOFF.md says what is on disk.** A channel record naming an answer file that is not on disk gets a 🔴 line. «TRUNCATED-BY-LIMIT» is read only from a line that declares it, never from «not reached» or «: none» in the text.
- **Plan lines.** A switched-off channel: «only its own name starts it (`--only <name>`) - a group word, a panel or the default skips it» (it used to say a group word could start it). The «--panel X would ALSO run / DROP» lines leave out the channels that run only when named.
- **Docs (EN + RU).** Without the opencode CLI its four free voices stay in the plan as `[RUN ]` and each fails at dispatch with «binary not found», spending nothing; «without opencode» leaves them out (README and INSTALL used to say they «do not start»). Nemotron 3 Ultra's OpenRouter route also answers `--ask` on an OpenRouter key when opencode is missing (with opencode it answers there); `ocspark13free` is switched off, its free model left opencode on 2026-10-17; INSTALL's «`--ask` starts with this channel» holds without the Go overlay.
- **Registry notes name the vendor page instead of copying a price.** OpenRouter's Exa search is $0.007 per request on 2026-10-18 (nine notes said $0.005); Meta's Spark 1.3 Contributor allows 150 requests a minute against Standard's 3,000 (the notes said 100 and «30x»); the OpenRouter Spark spend guard's arithmetic names its Standard 1.3 fallback; the OpenCode Go Spark note no longer promises a run-time fall-through that does not exist (a cascade picks one member when the plan is made).
- **Anthropic's plugin directory.** `.gitattributes` no longer asks for CRLF on `*.ps1`: the directory refused the repository before scanning for that rule (PowerShell 5.1 and 7 both run the scripts with LF endings). The plugin folder's `CHANGELOG.md` is now a trimmed copy, the newest releases up to 64 KiB and then a pointer to this full file, because the directory holds for a reviewer every non-image file of 256 KiB or more and named this one (410 KB); `update_check.py` still finds there the section of the version it just installed. The build prints the plugin files that are still 256 KiB or more (the code and the registry).

## 1.113.5 — 2026-10-18

From the first full panel of the three new free opencode voices: seven of eight answers were complete, and the report counted four.

- **«opencode» names the opencode voices.** The word was the alias of `ocspark13free`, whose free model left opencode on 2026-10-17, so «only opencode» / `--only opencode` ran only that dead model and «without opencode» excluded nothing. It is now a group of every opencode channel: «only opencode» runs the ones that are on (in the kit the four free voices), «without opencode» drops them, and a switched-off member starts only by its own name. «опенкод» works too.
- **A complete opencode answer after a recovered error is graded complete.** opencode exits 1 after a mid-run transport error (ECONNRESET) even when it retried and the model finished; three complete reviews were graded FAILED. When opencode's own store records the last step as finished (`stop`) and the end marker is on the last line, the answer is now graded ok, with a ⚠ note naming the error. Anything less stays FAILED.
- **The agy retry keeps both attempts.** When agy's second attempt replaced the first (a plan instead of the review, or sources cited and none opened), the round wrote the second answer over the first while the note said the first was kept. The first now moves to `<CHANNEL>.first.md`, the note names it, and HANDOFF.md lists both attempt files instead of calling the retry file an orphan.
- **Docs and printed text:** Muse Spark's automatic Standard fallback costs $1.25 / $4.25 per 1M tokens (README, INSTALL); the `--ask` line names an extra whose web searches bill (`ornemotron3ultra`) instead of saying a second opinion costs nothing; INSTALL no longer says the opencode CLI decides which channel answers `--ask` first; without opencode the cheap panel runs four models (README); two stale registry notes.
- **Known, not fixed here:** opencode v2 resumes an interrupted session when a later opencode server starts on the same store («The server restarted while you were working»); in that panel a free voice's brief ran again 23 and 93 minutes later, with nobody collecting the answer. A private data folder per free run was measured to work (a free model answered from a fresh folder in 6 s, the shared store untouched); it ships once its side effects (MCP sign-ins, tool downloads) are measured.

## 1.113.4 — 2026-10-18

The plugin directory's automatic check stopped the plugin on one finding: «Secret in a shipped file» in `doctor.py`. There is no real key in the kit; the finding was the fake key shapes `doctor.py` feeds to the secrets gate to prove it catches them, written out in full. A scanner cannot tell a fake key from a real one, so the kit no longer spells any.

- **`doctor.py` and `selftest.py`:** the seven fake credential values (a bearer header, a private-key header, an AWS-style key id, a Slack-style token, a long `MODEL_API_KEY` test value) are each written as two joined fragments. The values the gate sees are byte-identical, and `doctor.py` still reports every detector live with no false positive.
- **`hooks/hooks.json`:** the three `_doc…` keys, which Claude Code ignores and the directory flags as unknown, are replaced by the documented `description` key; the design notes stay out of the shipped file.
- **A selftest keeps it so:** `suite_prd003_no_credential_shapes` scans every shipped code, doc and registry file for credential shapes; on 1.113.3 it finds all seven.
- No behaviour changed.

## 1.113.3 — 2026-10-18

opencode stopped serving its free Muse Spark on 2026-10-17, so in 1.113.2 the Spark line of every first run failed. Three other free opencode models join the cheap panel, and the docs say that Spark now costs money.

- **Three free opencode voices in the cheap panel**, no key and no account: Nemotron 3 Ultra (`ocnemotron3ultrafree`), GLM 5.3 Flash (`ocglm53flashfree`) and DeepSeek V4.1 Flash (`ocdeepseekv41flashfree`). Run live together with MiMo v2.6 Flash on 2026-10-18: four of four answered and refuted the planted claim, quoting the docstring. GLM and DeepSeek run at effort max (their reasoning tokens at low and at max do not overlap, n=2) with a 65,536-token output limit, as MiMo Flash has; Nemotron takes no effort level, so none is sent.
- **The free Spark is off.** `ocspark13free` (`opencode/muse-spark-1.3-contributor-free`) answers «provider.no-route» and is gone from `opencode models`; it ships switched off. The cheap panel's Spark voice is now `spark13cont` (Meta key) or `orspark13cont` (OpenRouter), $0.10 / $0.20 per 1M tokens (the plan marks the OpenRouter route PAID); our first OpenRouter run cost $0.002.
- **`ocspark13go` has no fallback.** It fell back to the free Spark; a fallback that starts paying on its own is not one we ship.
- **One Nemotron voice.** The opencode Nemotron and `ornemotron3ultra` (OpenRouter) are one cascade: opencode first, OpenRouter only where opencode is missing (standard panel).
- **Hints.** `provider.no-route` has its own now: the model is no longer served, or the effort variant is not one it takes; free models come and go; check `opencode models`. The `provider.quota` hint no longer promises the free Spark, and the `--ask` list line names cascade twins as one voice.
- **Docs.** README and README.ru: the setup table, «There is no free Muse Spark any more», the «How to ask» counts (cheap 8, CLI only 6, standard 13, CLI only standard 7, for a reader who did steps 1-4, plus Codex for the standard rows), both panel tables, the fallback list, the Go paragraph, the data-terms paragraph. INSTALL, PRIVACY and SECURITY follow; INSTALL no longer says that every `opencode/` model is free.

## 1.113.2 — 2026-10-17

The first screen says what its sample run does and does not show. Nine reviewers read 1.113.1's new section: all nine caught the same arithmetic slip, and seven saw that a «dead links» column alone hid how many links were never confirmed.

- **README and README.ru, «What a real run found»** (was «What one run returns», too close to «What one run looks like» further down). A Live column beside Dead, with one line on what each means; † on the three routes the published version leaves off, and the intro says the seven are not the default panel. «26 min 31 s, 15 seconds more than the slowest voice» replaces «27 minutes, the time of its slowest voice», which the table's own 26 min contradicted. The awesome-claude-code rule is quoted whole, with its exception, and linked; MiMo Flash's quote is marked as cut; Spark's two dead links are named as one real page cited twice. The default panel's cost and `--dry-run` close the section, with a link to the console sample.
- **The data-flow sentence** names what the tool does on its own: a version check against GitHub at most once a week, as PRIVACY.md says.
- **The hallucination check** is described as what it checks: dead links, links cited without being opened, quiet refusals.
- The English README's terminal example says `--route "only CLI"` (it was the Russian phrase; both give the same plan); the tagline reads «Every AI model knows different things»; the Russian twin is reworded in eight places.
- No code changed.

## 1.113.1 — 2026-10-17

The README opens with what one run returns. Until now a first-time visitor read the promise and then, as the first section, a table of accounts, keys and CLIs: nothing on the page showed a run's output above that cost.

- **README and README.ru: «What one run returns», right below the tagline.** A real run of 1.113.0 (2026-10-17, seven CLI agents asked where this tool should be listed): time and the citation check per model, a rule our own notes had missed, a disagreement, and the gap between links cited and pages opened. It names the three of the seven that ran through channels the published version leaves off.
- **What leaves your machine is said on the first screen:** sending your document to the vendors you pick is the whole point, and the tool itself has no server and collects nothing (PRIVACY.md).
- No code changed.

## 1.113.0 — 2026-10-17

Muse Wonder starts only when you name it. Measured on 1.112.6: a standard panel without the Muse Code CLI ran the paid `wonder10` (Meta key, no per-run ceiling) or `orwonder` in every round; «only muse», «only openrouter» and «CLI only» pulled Wonder in; «only wonder 1.0» ran the paid `wonder10` even where the Muse Code subscription was ready.

- **No panel, default, «все» or broader group runs Muse Wonder.** `mcwonder10cont`, `wonder10` and `orwonder` are `explicit_only`; the standard panel has 11 models.
- **The model's word starts ONE Wonder, subscription first.** «вондер», «only wonder», «muse wonder», «wonder 1.0», «add wonder» start `mcwonder10cont` where the Muse Code CLI is installed. Where it is not, the run stops before paying and names the paid ones; «only wonder10» or «only orwonder» runs that one. A group whose channels are exactly one cascade (`wonder`) names that model; a broader group (a vendor, `cli`, `openrouter`, a panel) starts none of them, and a member that is also `enabled: false` still needs its own name.
- **«wonder 1.0» / «вондер 1.0» name the model, not the paid API channel.** They were model aliases of `wonder10`; «muse-wonder-1.0», the API's own id, still names `wonder10`.
- **The plan prints one 🔴 line per Wonder family left out**, with the words that start it.
- **INSTALL's Muse Code check is a real call**: `orchestrate.py --ask "Reply with the word OK" --only mcwonder10cont`. The old check, `muse model-profile show`, printed a profile for any id, an invented one too.
- **The «Muse Code is not signed in» hint names `--only wonder10` / `--only orwonder`.** It sent you to `--skip`, which since this version starts no other Wonder.
- **The way back:** `{"channels": {"mcwonder10cont": {"explicit_only": false}}}` in `~/.claude/model-orchestration.local.json` seats Wonder in the standard panel again, on the subscription.

## 1.112.6 — 2026-10-17

Route fixes from the review panel on 1.112.5. Each sentence below was run on 1.112.5 with a paid channel in the slot it turns off, and started a channel the speaker had excluded or never named.

- **«X вместо A и B» replaces both.** «grokbuild вместо kimik3 и codex» started codex; on the standard panel «grokbuild вместо codex и kimik3» ran the paid kimik3. An infix «вместо» joins only the names linked to it by «и» / «and» / a comma; after a comma, «вместо» starts a new clause.
- **The English word «or» no longer selects a channel group.** «only codex or grokbuild» started three paid OpenRouter channels: «or» was an alias of the `openrouter` group. A function word (or, and, the, no, not, и, а, но, или, в, на, с, …) never names a channel or a group.
- **Negations after the name, far from it, or in words the grammar did not list are caught.** «codex не нужен, возьми grokbuild», «добавь grokbuild, codex не трогай», «а codex пропусти», «codex в сторону», «запрети codex», «никакого codex», «за исключением codex», «don't ever use codex», «don't you dare use codex», «codex запрещён», «use neither codex nor grokbuild» and «не‐используй codex» (a Unicode hyphen) all started codex. «за исключением», «исключая», «excluding», «пропусти», «не нужен» are exclusions now; for the other shapes the second check reads the whole clause, also the words after the name, and stops the run with the way to write it. That check still never changes a plan.
- **A replaced channel takes every paid twin of its group with it, also the ones before it.** «grokbuild вместо orspark13cont» with the free Spark not ready ran the paid spark13cont; «grokbuild вместо orwonder, не используй mcwonder10cont» ran wonder10. Twins whose cost is `mid`, `cheap`, `metered` or `expensive` count as paid, so «codex вместо orgemini38flash» also leaves agy38flash off.
- **A free channel you name that is not ready here STOPS the run** instead of handing its voice to its paid twin with a PAID line («добавь kimik3free» without its key ran the paid kimik3). Name the paid channel to pay for it, or leave the free one out.
- **«why not skip codex» excludes codex.** 1.112.5 added it: the double-negation rule read «not skip» as «use». «почему бы не» the same.
- **«только не: codex», «only not: codex», «только не? codex» exclude codex.** Punctuation after «не» made 1.112.5 run codex ALONE.
- **Every n't form excludes:** «shan't use codex», «hasn't», «mightn't», «ain't», «isn't to use codex» added codex.
- **«no one but X», «nobody but X» and «ничего — кроме X» (with a dash) mean only X.** They ran the panel without X (the paid kimik3 then carried the Kimi voice). «without excluding X» keeps X (it dropped the free Spark and ran the paid spark13cont).
- **No more false stops on** «не исключительно codex, но и grokbuild», «добавь grokbuild и не забудь codex», «don't exclude the codex»: 1.112.5 refused them, they run as written.
- **A run-time fallback whose model the route replaced stays off.** «grokbuild вместо ocmimo26flashfree» left the metered mimov26flash armed as mimov26pro's fallback, so a mimov26pro failure would have brought the replaced model back, paid. The plan prints why it is off.

## 1.112.5 — 2026-10-17

Route grammar fixes from the review panel on 1.112.4, each reproduced on the code before it was changed (a paid channel in the slot the sentence turns off), and attachments by path for three more CLI kinds.

- **«только не X» and «всё что угодно, только не X» exclude X.** Every release so far started X ALONE: a bare «не» is no instruction word, so «только» kept its meaning. «only not X» and «лишь не X» the same.
- **English negations exclude.** «don't pick codex», «don't add codex», «never use codex», «doesn't use codex», «won't use codex», and «don’t use codex» typed with a curly apostrophe started the expensive codex; «don't only use codex» ran codex alone. They exclude it now («don't only use codex» adds codex to the panel).
- **«A -> B», «A, замени на B» and «A replace with B» run B instead of A.** Since 1.112.3 they kept A: «kimik3 -> kimik3free» ran the PAID kimik3 and switched the free one off. With more than one name on a side the run stops and asks for «B вместо A». «замени A на B» and «replace A with B» still stop.
- **«Y вместо того чтобы использовать X» runs Y.** Since 1.112.4 it ran X («вместо того» was read as «instead of it»). «instead of using» is an instruction word too.
- **A replaced channel's paid twin stays off when another member of its group is only excluded.** «grokbuild вместо wonder10» with `--skip mcwonder10cont` ran the paid orwonder; the same held for kimik3 and orspark13cont.
- **«вместо A и B возьми C» replaces A and B.** B used to start.
- **A negated exclusion includes.** «не без X», «не исключи X», «don't exclude X», «don't skip X» excluded X; with the free Spark that switched the free channel off and the paid spark13cont on.
- **«только добавь X» adds X to the panel** (1.112.4 ran X alone). «не-используй X» with a hyphen is no longer read as «используй X». «ничего кроме X» means only X (it ran everything except X).
- **When a free channel you named is not ready here and its paid twin carries the voice, the plan says PAID per call.**
- **A second check that does not share the grammar.** When a negation word stands right before a channel's name and the route would still run that channel («только grokbuild и не codex», «добавь grokbuild, но не codex» started codex), the run stops and says how to write it. It never changes a plan.
- **Two readings stop:** «не используй A, B вместо C D» (it ran D and dropped B). Clearer messages for «не используй ничего, только X» and for «вместо него» after two names; «кроме того, …» and «без разницы, …» are connectives, not exclusions.
- **opencode, MiMo Code and Kimi Code read attached material from disk, like codex, Antigravity and Grok Build.**
  With `--attach` / `--attach-dir` these three CLI kinds used to receive every file INLINE in one message (they
  arrived after the rule «CLI agents get paths, not files» and were never added to it), and their working folder
  held no file, so a reviewer could not open, search or run anything it was given: in a 21-file review the Spark
  voice got 229K characters of text while codex and Grok Build read and ran the files by path. They now get the
  absolute paths (of the vetted copy for folders) with the shell-on contract: read only, change nothing. Muse Code
  (file tools limited to its workspace) and the API channels still get the text inline. The plan line, `--help`,
  SKILL.md, `references/briefs.md` and AGENTS.md said attachments go inline to every channel and CLI channels get
  the path as well; the CLI channels get the path only.

## 1.112.4 — 2026-10-17

Route grammar fixes from the review panel on 1.112.3, each reproduced on the code before it was changed.

- **«don't use X» excludes X.** The router kept the shorter «use» it found inside «don't use» / «dont use» and read the sentence as «use X» (since 2026-09-14): «don't use codex» started the expensive codex on the cheap panel, and the README's own example «don't use openrouter» excluded nothing (on the standard panel every OpenRouter channel still ran). «just use codex» ran the whole panel. The longest instruction word now wins, and an instruction word counts only where a word starts («refuse codex» is not «use codex»).
- **«не» and «только» keep their meaning next to another instruction word.** «codex не используй, а используй grokbuild» ran codex; «только используй codex» and «только вместо grokbuild возьми codex» ran the whole panel. «не только codex, но и grokbuild» now adds both (it excluded both).
- **«вместо X используй / поставь / возьми Y» switches X off.** X stayed on (on the standard panel «вместо codex поставь grokbuild» kept codex). «возьми» and «бери» are add words now.
- **«вместо него / неё / них / этого» replaces what came before it.** «kimik3, вместо него kimik3free» ran the PAID kimik3 and switched the free kimik3free off.
- **A replaced channel does not come back on its paid twin.** «codex вместо agy38flash» also ran orgemini38flash (the same Gemini through OpenRouter, paid per call), with no reason in the plan. A channel you only exclude («не используй agy38flash», `--skip agy38flash`) still hands its voice to the twin, as before; that plan line now says the twin is PAID per call.
- **A family member named as the one to replace is replaced.** «кими вместо kimik3» and «вместо kimik3 возьми кими» on the standard panel ran the PAID kimik3; now kimik3 is off, and when no other Kimi voice can start (the free ones ship off) the run stops and says so.
- **Unclear sentences stop and say how to write them**, instead of guessing: a trailing «не используй» after another instruction («kimik3 вместо kimik3free не используй» ran the PAID kimik3); «вместо X» with nothing that replaces X; «не используй A, B вместо C» (two readings with opposite costs); «A вместо B вместо C». Clear forms run as before: «grokbuild не используй», «не используй kimik3free вместо kimik3», «только grokbuild, вместо codex agy38flash».
- After a «не», «вместо A B» replaces A with B («не используй grokbuild, вместо codex qwen38maxcli» ran codex).
- Both readers of a route - the one that switches channels and the one that decides what you named - ask one function what each «вместо» means.
- README: «only kimi» on the default cheap panel stops and asks you to name `kimik3` (since 1.112.1); the «You say» table and two paragraphs still said it starts the paid channel.

## 1.112.3 — 2026-10-16

Route grammar fixes from the review panel on 1.112.2, each reproduced on the code before it was changed.

- **«X вместо Y» swaps the right way.** «kimik3free вместо kimik3» («kimik3free instead of kimik3») ran the PAID kimik3 and switched the free kimik3free off; «codex вместо grokbuild» ran grokbuild. When words came before «вместо», the router moved the marker to the front and read the first name as the one to replace (since 2026-09-14). Now the name before «вместо» is the replacement and the name after it is the one replaced - also inside «только ...» / «включая ...». «вместо X возьми Y» and «не X, вместо него Y» are unchanged.
- **«только X, добавь Y» runs Y too.** The «add» switched Y on and the «only» rule switched it off again («not in the 'only' list»), in either word order. A name that «добавь/плюс/включая» or a replacement gives in an «only» sentence now belongs to that «only».
- **Names on both sides of a «не» are refused, not dropped together.** «codex, не используй grokbuild» and «kimi не используй kimik3» excluded every name in the sentence; now the run stops and says how to write it («только codex, не используй grokbuild», «включая ...»). A trailing «grokbuild не используй» still excludes.
- **«вместо» with more than two names.** «вместо grokbuild возьми qwen38maxcli, codex»: codex is a second replacement (it was left off as a new «target»). A group after «вместо» is replaced as a whole («вместо кими возьми grokbuild» turns every Kimi channel off; one Kimi member used to become the replacement).
- **A member you name and also `--skip` does not hold its family.** `--only wonder mcwonder10cont --skip mcwonder10cont` ran an empty round; it now stops with «you excluded it in this run».
- The two readers of a route - the one that switches channels and the one that decides what you «named» - now order the words through one shared function, so they cannot drift apart again.

## 1.112.2 — 2026-10-16

Fixes from the review panel on 1.112.1, and one found while checking them.

- **An exclusion inside «только <group>» is kept.** «только cli без codex» ran codex, and in the kit «только кими, не используй kimik3» ran ONLY the paid kimik3: when a sentence both named a group and excluded one of its members, the group's «only» list switched the excluded member back on (since 2026-08-14), and 1.112.1's free-to-paid stop read the excluded name as «the human named the paid channel». Now the exclusion holds, a name inside «не/без/кроме» or the channel being replaced («вместо») does not count as naming it, and when a run excludes every voice of the family it named, it stops and lists each one with the reason.
- **The free-to-paid stop knows what can run on this machine.** In the kit, «только вондер» on a machine without Muse Code passed the stop (the subscription member counted) and then ran the paid `wonder10`, which has no per-run ceiling. A member that is not ready here (its CLI or key is missing) now counts as one that will not start, so the run stops before spending and says «not ready here».
- **A member you name starts; one you exclude does not hold the family.** `--only kimi kimik3free` stopped «kimik3free will not start» right after naming it; `--only kimi --skip kimik3free` (free Kimi on) ran nothing at all. Both fixed; the stop now says «you excluded it in this run».
- **opencode:** `opencode --version` is read from «opencode vX.Y.Z» (or the last bare version line), so a wrapper's banner printed first cannot pass for the version; on v1 a channel never gets `--standalone`; the v1 error names the binary it found. Checked on opencode 2.0.31 (the npm release since 1.112.1): `--standalone` is still found and the review switches are still in the binary.
- Scope of 1.112.1, stated plainly: the review switches act on opencode's private server (MiMo Flash); the Spark channels run on the shared background service and still send the home folder's `AGENTS.md` - open. The free-to-paid stop concerns a family word on a panel that holds none of that family; the standard panel includes the paid Kimi by design.
- New known failure: AIHubMix's 429 «limit of the free model quota» (the key's free allowance is used up; a re-run fails the same way). A stale registry note that still said `npm install -g opencode-ai` is marked superseded.

## 1.112.1 — 2026-10-16

Fixes from the review panel on 1.112.0.

- **The install line installed the wrong opencode.** README, README.ru and INSTALL said `npm install -g opencode-ai`; that package is opencode **v1** (1.19.2 on 2026-10-16). The harness speaks **v2**: `npm install -g @opencode/cli`. On v1 the free Spark voice (the cheap panel's Spark seat and the default `--ask` channel) failed in 1.5 s and MiMo Flash ran without its output limit. The docs name the v2 package now (with `npm uninstall -g opencode-ai` for anyone who followed the old line). The harness asks `opencode --version` once per run; on v1 it stops a `model#variant` channel with that fix in the error instead of «UnknownError», and notes it on the others.
- **A family word no longer turns a free habit into a paid call in silence.** In the kit, «только кими», `--only kimi` and «только кими бесплатно» started the paid OpenRouter Kimi (about $1.38 a run): both free Kimi routes ship off, and the plan never said «paid». Now, when every member a family word would start is paid per call and the family declares a free or subscription member that will not start, the run stops before spending and names both; `--only kimik3` runs the paid one on purpose. A family with no free route keeps the 1.110.0 rule (Wonder), and every paid member such a word starts says «PAID per call» in its plan line.
- **opencode reviewers no longer get your home folder's `AGENTS.md`.** Measured on a local stand-in provider: opencode 2.0.29 walked up from the reviewer's working folder (under your home on Windows) and put `~/AGENTS.md` into every review prompt. Reviews now set `OPENCODE_DISABLE_PROJECT_CONFIG` (and its twin name); a `--task` run keeps the project's files. This acts on the private server (`--standalone`, MiMo Flash); a run on opencode's shared background service gets that service's environment. `~/.claude/CLAUDE.md` was not in opencode's prompt.
- **No reviewer inherits your shell's `PWD`.** opencode took its working folder from it (1.112.0 fixed opencode alone); the harness now drops `PWD` before any channel starts, for every CLI.
- New known failure: AIHubMix's 403 «concurrent request limit» (the same key busy in another run) is named, with what to do.
- Smaller: the opencode limit merge names a limit it replaced and no longer raises on a non-object `limit`; a model id without `provider/` gets its own note; the `--standalone` check looks past a big file without the flag (npm's platform packages); a failed registry read for `opencode_limit` is logged; README FAQ: the standard panel is about $2.5 a run, not $3.2; «every paid channel has a ceiling» now says most do and `wonder10` does not; two stale registry notes are marked superseded.

## 1.112.0 — 2026-10-15

Kimi and opencode, after a panel on 2026-10-15 lost two of six voices and printed «the model stopped
before finishing» for both:

- **`nvkimik3` is off.** NVIDIA retired `moonshotai/kimi-k3` on 2026-10-15 at 08:00 UTC: every
  request now answers HTTP 410 «has reached its end of life». The cheap panel runs without a Kimi
  voice (5 models) until another free route exists; `kimik3` (OpenRouter, paid) answers in the
  standard panel. Naming `nvkimik3` on purpose still starts it, and the run ends on the 410, named.
- **«only kimi» runs a Kimi again.** The rule «a family word names its family when the chosen panel
  holds no voice of it» (1.110.0) counted a member as present when it was merely DECLARED on the
  panel. With `nvkimik3` off and `kimik3free` local-only, the kit's `--only kimi` and «только кими»
  ended «running 0 channel(s): NONE» (exit 2). A member now counts only if the panel would start
  it, so the word names `kimik3` (OpenRouter, paid) and the plan says why. Checked over all 11 group
  words, as a flag and as a phrase, in the shipped and in the source registry: this is the only plan
  that changes.
- **A retired model is named.** When Kimi Code CLI's session log shows the turn ended on an HTTP
  status, the round says which; a 410 reads «the vendor has retired this model» with what to do,
  and the vendor's own end-of-life sentence maps to the same cause on any channel.
- **opencode's output limit is named.** When opencode's own store says the run's last step ended
  with `finish: length`, the round prints OPENCODE OUTPUT LIMIT REACHED with the reasoning / answer
  split and the limit, instead of a missing end marker.
- **MiMo Flash Free (`ocmimo26flashfree`) gets a larger output allowance.** opencode's catalogue gives
  the free model 32 000 output tokens, and reasoning counts against them: on 2026-10-15 it reasoned
  32 002 tokens into a review and wrote nothing (8 of 88 such runs since 10-01). The channel now
  carries `opencode_limit` (context 200 000, output 65 536), which the harness passes as the run's
  `OPENCODE_CONFIG_CONTENT` with `opencode run --standalone` - a private opencode server started
  with that run's settings. Measured: opencode then asks for the configured limit instead of
  32 000, and the free gateway wrote 86 562 tokens in one step when allowed 131 072. 65 536 leaves
  most of the 200 000-token window for the brief. An opencode without `--standalone` keeps the
  catalogue limit and the run says so.
- **opencode reviewers work in the harness's neutral folder.** opencode takes its working folder
  from an inherited `PWD` over the folder it is started in, so a harness launched from Git Bash ran
  its opencode reviewer inside the folder the shell was in - usually your project, with its
  `AGENTS.md` and files (measured in both the shared-service and the standalone mode). The child now
  gets `PWD` = its own folder.
- **opencode does not update itself during a run.** Harness runs set `OPENCODE_DISABLE_AUTOUPDATE=1`;
  an opencode update replaces the installed package through npm, and for those minutes there is no
  `opencode` command at all. An opencode window you open yourself can still update; setting the
  same variable for your user account stops that too.
- **README and INSTALL** stop describing the NVIDIA route: step «2b» is gone, the cheap panel is 5
  models («CLI only» 4), the standard one 12 with Kimi K3 through OpenRouter, its cost about $2.5 a
  run; the channel off-switch example now uses `ocmimo26flashfree`.

## 1.111.5 — 2026-10-14

MiMo Code (`mimov26pro`):

- **Your Claude Code instructions no longer ride every MiMo review.** MiMo Code's Claude Code
  compatibility put `~/.claude/CLAUDE.md` into each reviewer prompt, and on Windows the folder the
  harness runs it from (inside the system temp folder, under your home) let it also pick up an
  `AGENTS.md` from your home folder. MiMo's own record of the prompt held both files in every
  harness run checked (132 of 132). The harness now starts MiMo with
  `MIMOCODE_DISABLE_CLAUDE_CODE_PROMPT=1` and, for reviews, `MIMOCODE_DISABLE_INSTRUCTIONS=1`; a
  `--task` run keeps the project's own instruction files and still drops the Claude Code one.
  Measured on that record: the system prompt went from 76 690 to 39 553 characters, and the tools
  offered did not change. The run log names what was kept out.
- MiMo's tools and MCP servers are unchanged in this release.

## 1.111.4 — 2026-10-13

Grok Build, after Grok's own review of 1.111.3 (each item below was checked in the code or with a
live Grok run before it was changed):

- **A grok that would load your Claude Code setup is not started.** When `grok inspect` shows
  imported items active despite the switches (a newer grok that renamed one), the brief is not sent
  and the error names the surfaces and how to turn them off; 1.111.3 only noted it and ran. A switch
  that is on with nothing behind it stays a 🔴 note, and an inspect answer whose switch cells have
  no true/false value is «not verified», never «verified off».
- **Each run names its Grok session** (`--session-id`, a fresh UUID), and the note after a timeout
  reads that session by name. 1.111.3 said a timeout never quotes another run's session; two runs
  sharing one `--task` folder at the same time still could. A session folder without Grok's
  `events.jsonl` is now named as such, and a tool call a deny rule refused is counted as refused -
  it used to read as «started and never finished», the sign of a stalled run (found on a live run of
  this release).
- **With bypass on, the reviewer cannot read Grok's own session records** (they keep each MCP
  server's command line and headers; on the author's machine 297 of them carry a key or token), Grok's
  MCP OAuth store (`mcp_credentials.json`), or the older kimi-cli config. Measured on Windows: the
  deny rules match backslash and forward-slash paths, and they also stop `cat <path>` in Grok's shell
  (1.111.3's comment said the shell could still read the file).

## 1.111.3 — 2026-10-13

Grok Build, after a review panel on 1.111.2 (six reviewers; each item below was checked in the code
or measured before it was changed):

- **Each run checks that Grok honoured the import switches.** Before the review the harness asks
  `grok inspect --json` (no model call, 0.2 s measured) and logs «imports verified off»; if a grok
  version ignores a switch, the run carries a 🔴 note instead of silently sending your Claude Code
  setup to xAI. 1.111.2 called the switches undocumented: ten of the eighteen are in xAI's settings
  reference (`docs.x.ai/build/settings/reference`); the `SESSIONS` and `CODEX` ones are not.
- **A timeout never quotes another run's session.** The sessions already in the run's folder are
  noted when it starts, so a retry in the same process or a second grok in a `--task` folder is not
  taken for this run (a newer file time used to win); if two changed, the note says so. Grok's
  slug + `.cwd` form for long folder paths, macOS's `/var` → `/private/var`, a relative `GROK_HOME`
  and one unreadable folder no longer hide the record.
- **«No session record» no longer advises a longer timeout**: it says Grok stopped before opening a
  session and how to check by hand. A transport decode error on its own is reported as the stall it
  is.
- **With bypass on, the reviewer cannot `read_file` the other CLIs' credential stores**:
  `~/.claude.json`, Claude Code's `.credentials.json`, every `auth.json`, `oauth_creds.json`, Claude
  Desktop's and Cursor's MCP configs, Kimi's config.
- **macOS / Linux**: the Grok binary is found as `grok`, also in `~/.grok/bin` (it was looked up as
  `grok.exe` only), and the `~/.grok/rules` preflight follows `GROK_HOME`.
- 1.111.2's notes said Grok no longer imports from Claude Code: Claude Code plugins still load (Grok
  has no switch for them), and so do the files in `~/.grok/rules/`. INSTALL.md now says so in the
  heading.

## 1.111.2 — 2026-10-13

The Grok Build channel (`grokbuild`) had stopped answering: on 2026-10-13 no panel got a review from it, and each run sat until its 40-minute timeout.

- **Grok no longer imports Claude Code, Cursor or Codex.** Out of the box Grok Build loads the MCP servers in `~/.claude.json`, Claude Code's skills, rules (the global `CLAUDE.md`), agents and hooks, and the same parts of Cursor and Codex. One MCP server that existed only in `~/.claude.json` made two servers fail at start and a built-in tool start and never return — six of six test runs hung, while the same call with the imports off answered in 10 seconds. The imports also sent your own instructions (about 9,700 tokens) and a list of your skills to xAI with every brief. The harness now sets the 18 `GROK_<CLAUDE|CURSOR|CODEX>_<SKILLS|RULES|AGENTS|MCPS|HOOKS|SESSIONS>_ENABLED=0` switches for each review; Grok's own config, MCP servers and your shell logins stay. Claude Code plugins still load: Grok has no switch for them.
- **A timeout now says where Grok stopped.** Grok prints its result only when it exits, so a stopped run used to report just «took longer than its allotted time». The harness now reads Grok's own session record and names the tool that started and never finished and the MCP servers that failed at start, with their own diagnosis. Grok runs in a folder of its own per process, so two panels running at once cannot read each other's record, and a timeout now also stops the MCP servers Grok had started.

## 1.111.1 — 2026-10-13

The Muse Code channel (`mcwonder10cont`) after its first review panel and a look at what it could reach.

- **Built-in web tools only.** With approvals off, every MCP server in the user's Muse Code settings started and the reviewer could reach its tools without a prompt — on the maintainer's machine 9 servers and 163 tools, among them creating GitLab issues and merge requests, paid Firecrawl crawls and monitors, and a browser driving the user's own Chrome. `--disable-write` and `--disable-shell` do not cover MCP tools, and Muse Code refuses to switch off a configured server for one run. The channel now passes `-c run.toolset=["web_fetch","web_search"]`: the servers still start, but the model is offered only those two tools. Measured on a live run: 2 tools offered, 0 MCP calls, the web question answered with the page quoted. The brief and its attachments arrive inline, so no file tool is needed.
- **No `MUSE_*` variables reach the CLI.** The Muse Code binary reads 87 `MUSE_*` names; the old filter (drop names containing KEY, TOKEN, SECRET or PASSW) let all of them through, among them `MUSE_CUSTOM_HEADERS` (extra HTTP headers, where a credential can ride), `MUSE_TRANSPORT_TRACE`, and the session ids Muse Code sets for its own child processes. The run needs none of them.
- **A run is OK only when it says so.** A crash after part of the answer had streamed (no final record, exit 1) used to be graded OK. Now the run must end with a completed record and exit 0; anything else is a warning, and the partial text is still saved.
- When `muse export` gives no token counts for a session, the report says so instead of leaving the columns silently empty. A toolset that names a tool the machine lacks (Muse Code then refuses the whole run) has its own diagnosis.

## 1.111.0 — 2026-10-13

Muse Wonder through the Muse Code CLI, on your Muse Code subscription.

- **New channel `mcwonder10cont` (kind `musecode`).** Meta's Muse Code CLI running `muse-wonder-1.0-contributor`, the Contributor variant of Wonder that only Muse Code subscriptions offer (the Model API answers 404 for that id). Standard panel only. It is first in the Wonder cascade: a round runs it wherever the Muse Code binary is installed, and `wonder10` / `orwonder` only where it is not. Nothing is billed per token; the run counts against your plan.
- **No API key reaches it.** Muse Code prefers `META_API_KEY` over your login and would bill that key instead of the plan, so the CLI gets an allowlisted environment: no `META_API_KEY`, no `MODEL_API_KEY`, no other vendor's key. Not signed in: the run stops at once with `missing meta credentials`, and the report says to run `muse login`.
- **No writes, no shell, no approval prompts.** The CLI runs with `--disable-approval --disable-write --disable-shell`: it reads and searches, writes no file and has no shell; its OS sandbox stays on. The built-in read-only permission profile was tried first and hung: the first web fetch asked for a network approval that a headless run cannot give. Approvals off means the safety directive rides the brief, as on the other CLI channels without prompts. The prompt goes in through a file, never the command line; on Windows the harness runs the Muse Code binary itself, not the `muse.cmd` launcher.
- **Effort `xhigh`.** Measured on 2026-10-13 on a subscription: the CLI accepts `max`, but `max` thought no more than `xhigh` (reasoning 397–428 vs 441–455 tokens, n=2 each, all answers correct). The channel's ladder stops at `xhigh`; a tier or an overlay asking for `max` is clamped to it.
- **The prompts of a Contributor CLI seat:** the MCP page-reader hint and the standing training-tier note, as on the other Contributor CLI channels.
- Tokens come from the session's own log (`muse export`), the served model from the server's stream record. No automatic fallback to the per-token `wonder10` when the plan's limit is spent; name it yourself (`--only wonder10`).
- `wonder` / `вондер` and `muse` / `муза` now include the new channel.

## 1.110.0 — 2026-10-13

Muse Wonder, Meta's most capable model, joins the standard panel.

- **New channels `wonder10` and `orwonder`.** `wonder10` is Meta's Model API `muse-wonder-1.0` on your `MODEL_API_KEY`; `orwonder` is OpenRouter's `meta/muse-wonder` for an install with only an OpenRouter key (spend guard $5 per run). Both at effort `max`. They form one cascade, so a round runs one Wonder, the Meta key first. Standard panel only: $4 in / $20 out per 1M tokens, 40× / 100× Spark Contributor. On the API Wonder exists in Standard mode only (Contributor mode is not offered for it).
- **Words.** `wonder` / `вондер` start Wonder. `muse` / `муза` / `meta` now mean both Meta lines (Spark and Wonder). `spark` / `спарк` still mean Spark alone.
- **`--only wonder` under the default cheap panel no longer runs an empty round.** When the chosen panel holds no voice of a named group, that group's channels count as named. A group that has a voice in the panel still cannot pull in its other members.
- **An http channel's own `effort` is no longer overwritten by the tier.** The tier set Spark's ceiling (xhigh) on every model behind the Meta endpoint, so Wonder's `max` would have gone out as `xhigh`. The Spark channels declare no effort of their own and are unchanged. `echocheck.py` now varies such a channel's own effort.
- Measured on 2026-10-13: through the Meta API, `max` vs `xhigh` gave 988–1019 vs 697–792 output tokens (n=2 each, disjoint). Through OpenRouter, `max` is accepted: reasoning 1151–1431 vs 1019–1197 tokens (overlap at n=2). All 8 answers were correct.

## 1.109.0 — 2026-10-12

Where a run writes: no new folders in a drive root, and no CLI started under a project's instruction files.

- **A new folder directly in a drive root is refused.** `--out D:\r149-panel` (or `--workdir` with `--task`, or the default `./reviews` started from `D:\`) stops with exit code 2 before anything is created, and the message names a place made for scratch: the per-user folder (`%LOCALAPPDATA%\ai-second-opinion\runs`, `~/Library/Application Support/...`, `~/.local/state/...`), or a top-level `AI_Scratch` folder when the drive already has one. 1.108.4 created the folder and its `run.log` even on `--dry-run`. A top-level folder that already exists is not new, so a panels folder kept there for months keeps working. Why: one project's sessions left 60 folders in the root of one drive, a fresh `<round>-panel` / `-tmp` / `-out` each time, because every instruction said only where NOT to write.
- **`--out` inside a project: the answers stay, the CLI working folders leave.** codex (`-C`) and agy (cwd) run inside their `<channel>-ws` folder, which sat inside `--out`; with `--out` below a `CLAUDE.md` / `AGENTS.md` / `GEMINI.md` / `.git`, a CLI started there loads that project's instruction files and sends them to its vendor (the leak `neutral_cwd()` already closed for every other kind). Now the `-ws` folders go to a fresh folder under TEMP (swept after 3 days) and the plan and `run.log` say so; the answers, `REPORT.md` and `run.log` stay where you asked. Refusing such an `--out` was not an option: of 463 runs on one machine, 212 had it, in 8 projects. A marker in the home folder itself is user-level and does not count (TEMP sits below it on Windows, so moving could not help).
- `--help` explains both rules; SKILL.md's example no longer puts the brief and the run in TEMP.

## 1.108.4 — 2026-10-11

- **MiMo CLI: Claude-import disabled in the child process.** `mimo.exe` scans every changed Claude transcript on startup — measured 8.65 GB peak RSS on the operator's machine (×14 per transcript byte), versus 0.75 GB with the import off. The harness now sets `MIMOCODE_DISABLE_CLAUDE_IMPORT=1` in the subprocess environment so that panels never trigger the scan, regardless of the parent session's own env. Timeouts unchanged.

## 1.108.3 — 2026-10-11

- **Kimi K3 (NVIDIA) timeout raised from 60 to 90 minutes.** P310 in iron-benchmark timed out at 60 minutes with 16 API requests done and 24K output tokens written — Kimi had captured routes and archives but had not started the review itself. The NVIDIA free endpoint's 45–56 s first-token latency on every step means a 6-question brief with SSH and dual-repo access does not fit in an hour.

## 1.108.2 — 2026-10-08

A garbled vendor reply is now named instead of offered for reading; REPORT shows, per model, what it was sent and what it wrote; opencode's token and cost figures come from its own store.

- **A reply that is not language is marked CORRUPTED OUTPUT.** Since 6 October NVIDIA's free `moonshotai/kimi-k3` endpoint has returned, on every Kimi run that produced text (4 of 4 here, 0 of 43 before), its own control tokens (`<|close|>`, `<|reserved_token_N|>`) mixed with fragments of words in several languages. Our request, the Kimi CLI and our code were unchanged; another client reported the same output from the same endpoint (GitHub `Alishahryar1/free-claude-code#2018`). 1.108.1 graded such a reply «UNVERIFIED — text present, read it», put it first in the reading order and blamed the brackets on the transport. Now a reply with three or more control tokens glued to text, or six per cent or more of mixed-script words, is `ok: false` with a «CORRUPTED OUTPUT» warning and banner, REPORT says «🔴 CORRUPTED», HANDOFF tells the reader not to open it, it does not count as an answer, and a run-time fallback still fires. A review that only quotes or discusses these tokens is not flagged (code spans and fences are blanked first); checked on 1 575 saved answers: the 4 garbled ones, no others.
- **REPORT: «Tokens per model».** For every channel that ran: what we SENT it (the system layer plus the brief as that channel received it, inline attachments and the bypass safety directive included) and what it WROTE, in characters and ≈ tokens (UTF-8 bytes ÷ 4, the harness's existing rule), beside the vendor's own meter, which now says `unknown` instead of `-` where the vendor reports nothing. The same `sent` / `wrote` figures are in `diagnostics.json`. A CLI agent's billed input is routinely 10-50× what was sent: it reads files on its own and re-sends the conversation at every step.
- **opencode channels: tokens and cost from opencode's own store.** The CLI's JSON stream sometimes carries no per-step usage frame, so the harness under-counted: a live run recorded 93 output tokens and no cost where opencode's store said 2 546 and $0.0097. The harness now reads the session's totals, including sub-agent child sessions, from `opencode.db` (read-only, by the stream's session id, numbers only; never `auth.json`), also after a timeout, and notes when the stream fell short.
- **Muse Spark on an OpenCode Go plan: the `ocspark13go` channel, off by default.** With an OpenCode Go subscription, `{ "channels": { "ocspark13go": { "enabled": true } } }` in `~/.claude/model-orchestration.local.json` runs Spark on the plan (`#xhigh`, its ceiling: `#max` is refused) and keeps the free `ocspark13free` as its run-time fallback: one Spark per round, and the free one runs only when the plan run gave no answer. A plan-limit stop arrives as `provider.quota`, the same code as the free quota's; its diagnosis now names both and the fallback.

## 1.108.1 — 2026-10-06

Fixes from the review panel on 1.108.0: a failure that already cost money is no longer re-run automatically, and the Qwen salvage keeps every answer it can.

- **A channel that already billed money is not re-run by itself any more.** The automatic retry after a transient stream error (since 1.84.0) also re-ran channels whose failed attempt had been billed: on 6 October GLM 5.3 billed $1.75, died on an upstream 429, and the retry billed again ($2.87 in all). Such a channel is now listed as «NOT AUTO-RETRIED - already billed», with what it cost and how to try again (the same command with `--only <channel>`); failures that cost nothing are still retried once. A metered API channel that reported no price but did generate tokens counts as billed.
- **Qwen Code CLI salvage, from the panel's findings.** HANDOFF.md now tells an answer read back complete from the CLI's session log («📜 Recovered») from a resumed, partial one («🛟 Salvaged»), and gives neither label to a salvage that produced no finished review. If the resume wrote its answer and then stopped, the answer is read from the log instead of being lost. The session is resumed even when its log was not found (an unknown session id fails in about a second). The turn-cap stop (exit 53) is named like the budget stop (exit 55). A stopped run that printed an empty error result, or noise on stdout, is still salvaged, and its cause is read from stderr. A draft followed by a tool call is not taken as the answer, and a salvaged text under 2,000 characters is not graded as a review.
- **Time:** the first run's limit now leaves room for both calls' 60-second kill margins, so the seat stays inside its 45-minute timeout (1.108.0 could overrun it by about two minutes); the salvage gets whatever time the first run left.
- Smaller: `max_tool_calls: 0` now means no tool calls (it became 50); Qwen's automatic skill writing (`memory.enableAutoSkill`) is off for panel runs too; inherited `QWEN_RUNTIME_DIR` and `QWEN_CODE_MEMORY_LOCAL` are cleared, so the session log stays where the salvage looks; the per-run memory folder is removed even when the call fails with an error; the «alias snapshot» note accepts real dates only (`-0902`, `-04-02`, `-2603`, `-2024-11-20`, not `-9999` or `-4096`); HANDOFF.md no longer lists the harness's own quote-check files as answers or as foreign files; the plan line and the registry describe the Qwen timeout as it now works.

## 1.108.0 — 2026-10-06

Qwen 3.8 Max: a run that stops at its budget keeps its answer instead of being run again, and the OpenRouter Qwen is no longer graded a failure for its own snapshot.

- **The OpenRouter Qwen answers; we graded it wrong.** OpenRouter serves the name `qwen/qwen3.8-max` as its dated snapshot `qwen/qwen3.8-max-0902`, and the harness called that a model substitution and failed answers of 22–63 KB. A served model that is the requested name plus a date (`-0902`, `-2026-09-02`) is now a note in the report («ALIAS SNAPSHOT»), not a failure; `-preview` or another model still warns. The README said «0 of our 8 runs answered»: our cost survey had also counted copies of one run as separate runs. Counted once per run, all 3 Qwen 3.8 Max runs since 1 September answered (16 of 20 since 7 August).
- **README prices recounted the same way** (median per distinct run, 1 September – 5 October): Qwen 3.8 Max ≈ $0.59 (was $1.02), GLM 5.3 ≈ $0.19 (was $0.54), DeepSeek V4 Pro ≈ $0.18 (was $0.11), Nemotron ≈ $0.07, paid Kimi ≈ $1.38 (n=3); the standard panel about $1.1 a run (was $1.8), $2.5 with the paid Kimi (was $3.2). «GLM's median is 44 minutes» was one run counted six times: its median is 16.
- **Qwen Code CLI (`qwen38maxcli`, local installs): a budget stop is saved, not re-run.** When the CLI stops itself at its tool-call cap or time limit (exit 55; the turn cap, exit 53, too - corrected in 1.108.1), or reaches our timeout, the harness first takes a finished answer from the CLI's own session log if there is one, otherwise resumes that session once with tools off and asks for the review now. HANDOFF.md marks such a seat «🛟 Salvaged»: a partial review that says which files it did not read. Measured: since 5 October 7 of 8 runs had stopped at our own 50-call cap and 1 at the time limit, and the automatic retry repeated the stop (14–17 more minutes a round). A budget stop is not retried any more; when the salvage fails too, the report names the budget that fired (it used to show only a gitlab MCP warning). The 45-minute timeout is split into 36 minutes of work and up to 9 for the salvage, so a round waits no longer than before (corrected in 1.108.1: that split left out the two 60-second kill margins and could overrun the timeout by about two minutes; it is now 34 minutes of work).
- **Qwen Code runs without sub-agents and without its auto-memory** (`--exclude-tools agent`; the memory is switched off by a per-run system settings file and an empty memory folder, so `~/.qwen/settings.json` is not changed; corrected in 1.108.1: the CLI still reads it for its key and MCP servers, and when a machine-wide Qwen settings file is in use the memory extraction stays as configured, with an empty memory folder). Measured: the memory extractor made one more model call after every answer and wrote «lessons» that later panels recalled.
- Smaller: the registry's `max_tool_calls` now reaches the call (channels.json had it since R128 and nothing read it); a timeout stops the Qwen CLI's whole process tree (best effort on Windows - corrected in 1.108.1); an auto-retried channel keeps its first attempt's cause and time in the report.

## 1.107.0 — 2026-10-05

Everything left open around Kimi K3.

- **«только кими» asks the free Kimi.** `kimi`, `кими`, `к3`, `k3`, `moonshot` and the Kimi model words were aliases of the PAID OpenRouter channel `kimik3`, so «только кими» paid about $1.38 a standard run while the free NVIDIA Kimi was ready. They now name the Kimi family (a group, like `grok` and `mimo`), and the cascade keeps one voice: in the default (cheap) panel the free `nvkimik3`; in the standard panel the paid one only when the free one cannot start. «не используй кими» now drops every Kimi (the NVIDIA one used to stay). `kimik3` by its own name, or «kimi openrouter», still runs the paid one.
- **A timed-out Kimi run stops its agent's commands too.** Measured: a Kimi run stopped at its timeout returned on time, but a 6-minute command its agent had started kept running afterwards. The CLI's whole process tree is now killed (`taskkill /T` on Windows, the process group elsewhere). The panel's worry that the call could hang past its timeout did not reproduce; the same kill covers it.
- **Kimi's numbers in the report.** Tokens (uncached, cached, output) and the model actually served are read from the CLI's own session log after every run; the report showed «-» for them. When another Kimi session on the same machine ran at the same time, the run says so: on one free key they share the rate limit (measured on 22 single-reviewer sessions: 15% of requests refused with 429 when overlapping, 6% alone; 9 of 12 overlapping sessions still finished, so there is no lock).
- **The brief file Kimi reads is deleted when its run ends** (it holds the whole brief; under a non-ASCII output folder it sat in a temp copy for up to three days).
- **The AIHubMix Kimi route has its agent on the same environment allowlist** as the NVIDIA one; it used to see every other vendor's key. That route (`kimik3free`, local installs only) is switched off while AIHubMix keeps answering `no_available_channel` (since 2026-10-02): in the cascade it stood before the paid Kimi.
- Smaller: the env-route check reads the ~160 MB script-installed binary in chunks instead of whole; SECURITY.md no longer says Kimi runs with `--auto`.

## 1.106.1 — 2026-10-05

Fixes from a full code audit by the cheap panel (four of six voices answered: Kimi K3, Grok 4.7, Gemini 3.8 Flash, MiMo v2.6 Flash). Each fix was checked by running the code, and the new selftest checks fail on 1.106.0.

- **The secret gate knows today's key shapes.** A bare OpenRouter key (`sk-or-v1-` + 64 hex) and OpenAI's `sk-proj-` / `sk-svcacct-` / `sk-admin-` keys passed the no-override gate and the log scrubber, because the old rule wanted 32 letters and digits right after `sk-`. Both now refuse the run and are scrubbed; prose such as «sk-learn» stays silent.
- **A free voice that dies mid-run says why.** When opencode's shared free quota ran out after a minute of work, the report showed a raw `step_start` frame («no stock diagnosis»), or no cause at all when some text had been printed. The last error frame of the CLI's stream is now read, and `provider.quota` gets its own explanation: the quota is shared by every free user, nothing is billed, re-run later or `--skip` it. The same code path serves the MiMo CLI.
- **A refusal longer than 800 characters is flagged.** It used to pass with no signal; now it gets a note to read its opening (a note, not a failure, because a real review can open with «I cannot provide a date for X, but…»). Russian refusals are recognised too.
- The auto-retry line printed `prior_cost=$0.0000` for channels that report no price; it says «unknown» now. A `node.cmd` on PATH is no longer taken for Node when starting Kimi (that would bring back the cmd.exe route). The Grok plan line calls the effort «this model's ceiling» only when it is.
- Docs: identifiers are reported by default as one line with a count and their kinds (`--warn-pii` lists them by line) — PRIVACY.md, SECURITY.md, README.md and SKILL.md said every run lists them by line. SKILL.md §0 said the bare command runs every enabled channel; it runs the default panel.

## 1.106.0 — 2026-10-05

The free MiMo v2.6 Flash and Kimi K3 through NVIDIA are in everyone's cheap panel now, and the standard panel asks Kimi once.

- **Cheap panel: 6 voices by default** (was 4): `ocmimo26flashfree` (MiMo v2.6 Flash, free through the opencode CLI the kit already uses) and `nvkimik3` (Kimi K3 through the Kimi Code CLI and NVIDIA's free endpoint) ship ON. «CLI only» runs 5, the standard panel 11, «CLI only, standard» 6.
- **One Kimi per run.** The paid `kimik3` (OpenRouter) joined `nvkimik3`'s cascade group as its last member: a standard run asks Kimi through NVIDIA when the CLI and the key are there, otherwise through OpenRouter. A cheap run never pulls the paid seat in. A local install that ran both now runs one (about $1.38 less per standard run).
- **Without the Kimi Code CLI or `NVIDIA_NIM_API_KEY`** the cheap panel answers with five voices: the preflight says what is missing, where the free key comes from and how to switch the channel off, and the channel ends at once without sending anything.
- **The vendor's install script works.** `kimi_bin()` also looks in `~/.kimi-code/bin`, where the official script puts its single binary (a terminal opened before the install has the old PATH). Measured with Kimi Code CLI 2.1.1: that binary, an empty Kimi home and only the NVIDIA key answered in 59 s. INSTALL.md has a Kimi Code CLI section.
- README: the «turn it on yourself» marks and the three-line opt-in block are gone; in their place, what an install without Kimi sees and how to switch a channel off. Costs: standard about $1.8 a run, about $3.2 when Kimi answers through OpenRouter.

## 1.105.5 — 2026-10-05

The README describes the panels as they are today, with dates, prices and the keys to get.

- **A new opening.** Each model is trained on different data and runs in its own harness, so each brings its own recommendations; every review ends with an UNASKED section; the models never see each other's answers. Any AI agent with a terminal can install and drive the tool, not only Claude Code: AGENTS.md is its map, and one standing line makes another agent react to "second opinion".
- **«Getting started»: one table of accounts and keys** (OpenRouter first, then opencode, Kimi Code CLI + NVIDIA key, agy, Grok Build, Codex), each with what it unlocks and what it costs on 2026-10-05.
- **«How to ask»: the plain phrases and what each one runs**, every phrase resolved in the kit tree (`only agy31pro` — the bare «agy 3.1 pro» is a route error, and «only agy 3.1 pro» also starts agy38flash).
- **Dated panel tables**: model, channel, transport (CLI agent or OpenRouter), effort, payment, price per 1M tokens and the median cost per run of our September–October runs. The kit ships 4 cheap / 10 standard; the free MiMo v2.6 Flash and Kimi K3 through NVIDIA ship off and are turned on with a three-line `model-orchestration.local.json` (6 / 11, measured).
- **Stale claims removed**: Grok «free during beta», agy «subscription», «a full run is under $2» (the standard panel is about $3.2), an example run on GPT-5.4. The example run is a real run of this version.
- INSTALL.md: the Grok Build heading no longer names a model version; agy is free on a personal Google account.

## 1.105.4 — 2026-10-05

A Kimi run that ends on reasoning-only replies gets advice that fits it.

- **The advice for that failure no longer sends the operator to shrink the brief.** It said: if it happens again, suspect the output budget and narrow the brief. On NVIDIA's free Kimi K3 endpoint, all 103 reasoning-only replies since 2026-10-04 came back 5 to 240 seconds after their request, including the three runs that ended this way (one of them had no sub-agent). Successful steps there ran at 12 to 27 output tokens a second, so a reply that used the whole 65,536-token budget would take 40 minutes or more. Those were empty replies, not a used-up budget, and a re-run is the remedy: on that endpoint, runs without sub-agents finished 12 of 14. The advice now says how to tell the two apart.
- **The Kimi session-log line shows the numbers for that:** how long the longest reasoning-only attempt ran, and the main agent's longest run of failed attempts on one step.
- **No change to the Kimi seat: it stays one reviewer.** A test on a real review brief allowed one sub-agent, with the limit written into the agent's instructions. The model kept to the limit. The run that used its sub-agent failed ten attempts in a row at the next step (nine empty replies, one `429`); the run that did not use it gained nothing over the current seat. On that endpoint, runs with sub-agents finished 0 of 4.

## 1.105.3 — 2026-10-05

A failed Kimi run now says why.

- **The report names the real cause of a failed Kimi run.** The harness sees only what the Kimi Code CLI prints, and a run that dies prints little. When a Kimi run fails, the harness now finds that run's own session log (`$KIMI_CODE_HOME/sessions`, else `~/.kimi-code/sessions`; the session written after the start whose prompt matches the one sent) and counts requests, `429` refusals, replies that held only reasoning, sub-agents and how many ran at once, and how the turn ended. It reads counts and error names only, never a prompt, a reply or a tool result. Checked on the runs that failed on 2026-10-04: one had 514 requests, 326 refused with `429` and 11 sub-agents at once; another 114 requests, 58 refusals and 27 reasoning-only replies. The report used to tell the operator to raise the timeout. It now says the endpoint rate-limited the run, and that more time does not cure a rate limit. A plain timeout and a plain `429` keep their old advice.
- **Kimi stream output whose content is a list of parts** (`[{"type": "text", ...}]`) is read; it was dropped.
- The selftest gives Kimi an empty home of its own (`KIMI_CODE_HOME`), so it never reads the user's real sessions.

## 1.105.2 — 2026-10-04

Kimi runs as one reviewer again. Investigated from the Kimi Code CLI's own session logs of every Kimi run on 2026-10-04.

- **The Kimi seat no longer launches its own sub-agents.** On three review rounds the Kimi Code CLI split the work across 5, 11 and 4 sub-agents of its own. They sent up to 44 requests a minute to the free NVIDIA endpoint, which answered most of them with `429` (4% of requests at 1-3 a minute, 32% at 4-6, 59-82% above that). Two rounds hit the 60-minute timeout with no answer; the third failed on replies that held only reasoning. All six single-agent runs that day finished. The harness now starts Kimi with `--agent-file`, a small agent definition that removes the two sub-agent tools (`Agent`, `AgentSwarm`) and keeps every other tool and the CLI's own system prompt. Before this, Kimi K3 through AIHubMix answered every request with `400 cannot be served` (see 1.101.7); that was the provider, not the harness.
- **A Kimi timeout keeps what the CLI had printed**, as MiMo and opencode do since 1.105.1. A stdout line that is valid JSON but not an object no longer crashes the Kimi channel.
- **A missing CLI no longer wins a cascade.** For the MiMo, Antigravity and Grok CLIs the readiness check said "ready" without looking for the binary, so on a machine without `agy` the cascade picked `agy38flash`, and `orgemini38flash`, which could have run, never started. The check now looks for the binary, as it already did for opencode, Claude, Qwen and Kimi.
- **A fallback that cannot be dispatched leaves a note** on the channel it was meant to replace, instead of vanishing.
- **Token and cost sums ignore JSON `true`/`false`** in the MiMo and opencode stream.
- **The plan line for `nvkimik3`** said "via AIHubMix, no effort control". It now names the NVIDIA host and the effort it sends, and both Kimi lines say "one reviewer (no sub-agents)".

## 1.105.1 — 2026-10-04

Hotfix after a six-model review of the 1.105.0 MiMo fallback.

- **The fallback no longer pays twice for one model.** It was skipped only when the free MiMo Flash channel reported `ok`; a whole Flash answer flagged INCOMPLETE by the end-marker check did not count, so the metered Flash ran again. "Answered" now means `ok`, or at least 2 000 bytes of text, the size the harness already calls substantial.
- **A few lines of narration are not an answer.** The trigger was "no text at all". In the review round the free Flash stopped at 125 bytes of narration when its free quota ran out. A channel that fails with under 2 000 bytes now gets its fallback; a substantial partial answer is still left to the reader.
- **A timeout keeps what the CLI had printed** (mimo and opencode): the text, and the tokens and cost of the steps it finished. A timed-out MiMo Pro run used to report no spend at all.
- **opencode channels now sum every step's tokens and cost**, as mimo does since 1.105.0. Measured in opencode's own session store: one record per step, `input` is that step's uncached tokens. A 27-step run summed 499,923 input tokens where the old parse reported the last step's 5,140. All opencode channels are free, so only token counts were wrong, never money.
- **The plan tells the truth about the fallback:** it prints the extra wall-clock (`up to 30m more`), prints the fallback OFF under `--no-fallback` and `--task`, and turns off a fallback whose channel needs `--accept-spend`.
- **HANDOFF.md names a fallback**, so the reader knows which file stands in for which channel.
- The registry note no longer says `--only` excludes the fallback: `--only mimov26pro` keeps it; `--skip` and route exclusions turn it off.

## 1.105.0 — 2026-10-04

- **A channel can now name a fallback model that runs once, after the round, when the channel left no answer.** `mimov26pro` (MiMo v2.6 Pro through the mimo CLI) names `mimov26flash` (MiMo v2.6 Flash, same CLI, same Xiaomi key). Pro has ended whole rounds with a 40-minute timeout and no file. The fallback runs only when Pro left no answer text. It does not run when:
  - the same Flash model already answered in that round (the free `ocmimo26flashfree`), so no round pays twice for one voice;
  - you excluded it (`--skip mimov26flash`, `--skip mimo`, or route text);
  - `--no-fallback` is passed, or in `--task` mode.

  The plan prints the fallback under Pro before anything is spent. The fallback answers into its own file, and its record carries `fallback_for`. A partial answer is left to the reader, because the end-marker check also flags complete answers.
- **`mimov26flash` is a new channel, off by default and not a seat in any panel.** It also runs when named directly. Measured before use: the Xiaomi API and `mimo models` both list MiMo v2.6 Flash, and 4 of 4 live calls answered. `--variant` did not measurably change its reasoning, so `effort=max` is not measured depth.
- **MiMo CLI costs were under-reported.** The CLI writes one `step_finish` per step, and the harness kept only the last. On a two-step call it reported $0.0004 instead of $0.0176. Tokens and cost are now summed over every step. The same parsing in `call_opencode` is not yet measured and is unchanged.
- **The `mimo` group now holds every MiMo transport.** `ocmimo26flashfree` was missing, so `--skip mimo` did not skip it and `--only mimo` did not run it.
- The auto-retry's dispatch is one function, which the fallback shares.

Selftest: 1752 checks, with TEMP inside and outside the home folder and outside git.

## 1.104.1 — 2026-10-04

Six outside reviewers read the 1.102.3 change: the session-start hook and its writes to Claude Code's `settings.json`. This release fixes what they found that held up against the code.

- **A Python that only cannot be reached is no longer treated as deleted.** The heal deletes or re-points a hook whose file is gone, and three cases looked like «gone»:
  - a path the OS would not let it check (no permission, macOS privacy);
  - a disk that is only unplugged (`/Volumes/...`, `/media/...`, `/mnt/...`, or an empty mount folder);
  - a drive letter mapped to a network share. This one was probed at every session start, and a dead share can stall one.
  Every doubt now counts as «not gone».
- **Only the script a hook runs makes it ours.** For an exec-form hook that is its first argument. Another tool's hook that merely mentioned our path as a later argument was taken for ours. It was deleted when that path was gone, and its program was replaced by our Python. A single-quoted path is now recognised too.
- **The end of a review round only re-points a dead interpreter. It never deletes a hook.** Deletion waits for a session start, where a live copy runs anyway. The replacement interpreter must also start a Python 3.9+ first: a file that merely exists can be the Microsoft Store stub.
- **A refused write is reported as one.** When Windows refused the rename (a program holding the file open, a read-only file), the message said the file «kept changing». It now says it could not be written.
- **Another writer's change is lost in fewer cases.** The changed-under-us guard now compares the bytes after the new file is on disk, right before the rename. The window that remains is that comparison and the rename.
- **The marketplace auto-update switch writes through the same guard.** `--auto-update on|off` for a plugin install had bypassed it.
- `--status` judges «the hook's Python is gone» the same way as the heal. An unplugged disk is reported as «cannot be reached now» instead of offering a reinstall.
- Selftest: `suite_r139_i4_hook_hotfix`, 9 checks. All 9 fail on 1.104.0, each on its behaviour.

## 1.104.0 — 2026-10-04

- **The Codex channel now runs GPT-6.1 Sol by default; it was GPT-5.5.** OpenAI lists GPT-6.1 Sol for all Plus, Pro, Business, Enterprise and Edu users in Codex.
  - The shipped effort stays `xhigh`, a tier below the top so that older CLIs keep working. An overlay that sets `max` runs it at `max`.
  - GPT-5.5 stays listed: «только codex 5.5» or `--set codex=gpt-5.5`.
- Selftest: the checks that named GPT-5.5 as the default now read the default from the registry.

## 1.103.1 — 2026-10-04

- **GPT-6 Astra's effort ladder corrected: it has no `none`.** The entry was written from a probe that tested `max` only, and it listed `none` by assumption. OpenAI's model page and the API's own 400 for `minimal` both list `low`, `medium`, `high`, `xhigh`, `max`. A `none` request is now clamped up to `low` in the plan. Before, it was sent and refused. `max` is unchanged and was confirmed live again.
- Selftest: two more checks in `suite_r141_codex_sol` (the ladder, and the `none` clamp).

## 1.103.0 — 2026-10-04

Two more models for the Codex channel: GPT-6 Sol and GPT-6.1 Sol.

- **`gpt-6-sol` and `gpt-6.1-sol` are listed models of the `codex` channel.** Pick one with a route («только codex 6.1 sol», «GPT-6 Sol») or `--set codex=gpt-6.1-sol`. The channel's default model does not change. Their effort ladders come from OpenAI's model pages and match what the API itself lists in its 400 for an unsupported value. GPT-6.1 Sol has no `none`: a `none` request is clamped up to `low` in the plan rather than sent and refused. Both models top out at `max`. The shipped default stays `xhigh`, and an overlay that sets `max` reaches them unchanged.
- **OpenAI's own spelling works for the older Sol too.** «GPT-5.6 Sol» lowercases to `gpt-5.6 sol`, and the new alias `6 sol` matches inside it, because the `.` before the `6` is not a word character. Without a separate alias that text would have run GPT-6 Sol. `gpt-5.6 sol` is now an alias of `gpt-5.6-sol`, and the selftest proves it is needed: a control run without it picks the wrong model.
- **`--set` resolves model aliases.** `--set codex=6.1-sol` (or any alias of a listed model) used to miss the slug lookup. It was then sent as typed: as an unknown-model hypothesis, with no effort clamp. It now resolves the way a route resolves the same word.
- **«codex sol» is refused instead of running the default model in silence.** The guard against dropped model words skipped short words (`sol` is three letters, `7` is one). So «только codex sol», which now matches three Sol models, and «только codex 7 sol», which matches none, both ran the default model without a word. A word that is part of one of the channel's own model aliases now counts as a model word, whatever its length. The route is refused, and the error lists the known models.
- **The plan's effort line no longer says «ceiling» for a lower rung.** Every Codex run printed «effort X (clamped to this model's ceiling)». When the effort was below the model's top rung, that line falsely said the model was at its maximum. It now says «this model's ceiling» only when that is true, and «this model's ceiling is max» otherwise.
- Selftest: `suite_r141_codex_sol`. It covers:
  - every spelling;
  - the alias control;
  - `--set` aliases;
  - the clamp on the new ladders;
  - the plan wording;
  - what `call_codex` receives under an overlay with `max` and without one;
  - the argv it builds.

## 1.102.3 — 2026-10-04

The session-start hook backlog from the R139 panel (MiMo v2.6 Flash).

- **One test for «this hook is ours».** `--install-hook`, `--uninstall-hook`, `--status` and the session-start heal used three different tests (a path shape, a case-sensitive substring, a case-insensitive one). They disagreed: an entry spelled with another letter case, forward slashes or through a link to the folder got a duplicate on install and survived uninstall, and install removed a neighbouring hook that runs `update_check.py.bak`. Now one function decides, and "this very copy" compares resolved paths.
- **install and uninstall no longer write over a concurrent change.** They read `settings.json` at the start and wrote it at the end. Install also runs from the automatic update at session start, while Claude Code is starting. Both now write only while the file still holds what they read; otherwise they read again (3 attempts), and a read that fails once (an antivirus scan) is retried.
- **A hook whose Python is gone heals.** The hook starts Python by absolute path; when that Python was uninstalled, every session start printed an error and nothing fixed it. Any working copy at session start and the end of the next real round now point such an entry at the Python running at that moment, and say so. On Windows a deleted `C:\PythonXY\` counts as gone (a mounted drive root is enough); an unmounted drive or a network path is left alone.
- `TMPDIR=$HOME` no longer makes the home folder "temporary" (it refused every install when `CLAUDE_CONFIG_DIR` was elsewhere). `--uninstall-hook` on an unreadable or broken `settings.json` refuses instead of saying "no settings.json". Settings writes are flushed to disk before the rename.
- Selftest: `suite_r139_i3_hook_identity` (11 checks; behaviour first, each guard with a control that fails without it).

## 1.102.2 — 2026-10-04

Hotfix from the rest of the cheap panel on 1.102.0 (MiMo v2.6 Pro, MiMo v2.6 Flash, Kimi K3 via NVIDIA), plus a live check of the 1.102.1 Kimi environment allowlist.

- **A broken `env_model` block fails closed.** A `kimicli` channel whose `env_model` is present but unusable (not an object; no `base_url`, `model` or `key_env`; a size that is not a positive integer) was read as "no block", which is the plain `config.toml` route: `nvkimik3` would have run the AIHubMix route under its own name, and an empty `{}` did the same. It now refuses before starting a process, is never ready for its cascade (the plan prints the problem and the next member runs), and the preflight names it. Only a channel with no `env_model` at all takes the `config.toml` route.
- **The CLI side of the same gap.** An env-routed channel also refuses when the installed Kimi Code CLI bundle no longer reads `KIMI_MODEL_*` (a content check of its `main.mjs`), instead of quietly running `config.toml`'s route after an upgrade.
- **The answer scan looks for real values.** Besides the pattern scan, which skips code spans so that reviews quoting a pattern do not trip it, every answer is searched for the values of this machine's secret-named environment variables (process environment and, on Windows, `HKCU\Environment`), code blocks included. Only the variable's name is printed. A placeholder never equals a real key, so this adds no false positives.
- **stderr is scrubbed before it is cut.** The `EXIT n: ...` warning of a failed CLI kept the first 300 characters and scrubbed them afterwards, so a key split by the cut matched no pattern. Four call sites.
- **Cascade wording.** When no member of a group is ready, the plan says so instead of "X takes priority".
- **Live check of the 1.102.1 allowlist** (`--only nvkimik3`, Kimi Code CLI 2.1.1 to NVIDIA, 200 s): the harness passed 38 of 99 variables; the agent's shell saw 50, with `KIMI_MODEL_API_KEY` set (the CLI reads its key from it, so an agent can always see its own channel's key) and none of the six other vendor keys the launching process held; its file read and web fetch worked.
- Selftest: `suite_r140_i4_env_fail_closed`.

## 1.102.1 — 2026-10-04

Hotfix from the cheap panel on 1.102.0 (Spark, Gemini 3.8 Flash, Grok 4.7; all three found the first item).

- **The cascade now asks the machine.** `_cascade_groups` were applied by `routing._apply_cascade`, which kept the first enabled member; the copy that checked keys and CLIs lived in `orchestrate.py` and was never called (since 1.48.0). On a machine without `NVIDIA_NIM_API_KEY`, `nvkimik3` ran into its refusal and `kimik3free` was silenced. `routing.resolve(..., ready=)` now takes a readiness callback, `orchestrate.py` passes this machine's (`_cascade_ready`: the key a transport needs and, for opencode / qwen / claude / kimi, the CLI binary), and the plan says why a member was skipped. Behaviour change: in the Spark group, a machine without the opencode CLI now runs the next ready member (`spark13cont` with `MODEL_API_KEY`, else `orspark13cont` with an OpenRouter key) instead of failing on `ocspark13free`. With none ready, the first member still runs and its preflight names what is missing. `routing.py` run on its own still prints registry order.
- **Kimi child environment.** A `kimicli` channel routed by `env_model` (`nvkimik3`) starts on an allowlist: what Windows and Node need, proxy and CA settings, and the CLI's own `KIMI_*` — no other vendor's key. Measured on Kimi Code CLI 2.1.1: its shell tool inherits the CLI's whole environment unfiltered, so an agent in auto mode could print every key the harness had. The plain `kimicli` call drops an inherited `KIMI_MODEL_*` (it would reroute `kimik3free`). A `--task` run of a kimi channel now gets the same git/pip fence as the other CLIs.
- **Diagnosis.** `400 status code (no body)` is Kimi Code CLI's text for any empty-bodied 400, not a mark of NVIDIA: the row now says so. It and the reasoning-only row moved below the rows a combined error should match first (key rejected, key limit, binary, output budget, 429). The reasoning-only row names the second cause the CLI itself gives: the reasoning used the whole output budget.
- **doctor** checks the key an enabled `env_model` channel needs. Preflight's "Kimi Code CLI NOT FOUND" no longer tells an env-routed channel to configure AIHubMix.

## 1.102.0 — 2026-10-04

A Kimi Code CLI channel can now be pointed at another endpoint without touching the CLI's own
config, and an NVIDIA API key is treated as a secret.

- **`env_model` for `kind: kimicli` channels.** The harness passes the route to Kimi Code CLI in
  the child process's environment (`KIMI_MODEL_NAME`, `_BASE_URL`, `_API_KEY`, `_MAX_OUTPUT_SIZE`
  and the rest, which the CLI itself reads), so `~/.kimi-code/config.toml` is never edited and the
  key is never written to disk or put on the command line. The key comes from the variable the
  block names (`key_env`). If it is missing, the channel stops with a message naming it, before
  any process starts. The first user is a local channel, `nvkimik3`: Kimi K3 on NVIDIA's free
  hosted endpoint. NVIDIA accepts at most 65,536 output tokens (the CLI's default is the model's
  whole window, which NVIDIA refuses with an empty 400). It is off in the kit, because it needs an
  NVIDIA key and the kimi CLI.
- **One Kimi voice per run.** `nvkimik3` and `kimik3free` are one cascade group: when the NVIDIA
  key is present, `nvkimik3` runs and `kimik3free` is skipped; without the key, `kimik3free` runs
  as before. A kimicli channel with `env_model` counts as ready only when its key is present.
- **NVIDIA API keys (`nvapi-…`) are secrets** to the payload gate (and so to `publish_audit`).
- Two failure texts measured on NVIDIA's endpoint now get their own explanation:
  - «400 status code (no body)»: an output limit above the vendor's range;
  - «containing only thinking content»: the endpoint returned reasoning only, and the CLI retries
    it by itself.

## 1.101.7 — 2026-10-04

A wrong explanation for one error message is corrected.

- **«The model … cannot be served at the moment» no longer reads as "the free model is busy,
  try later".** Called directly, the gateway (AIHubMix) returns an error code with that text:
  `no_available_channel`. It means AIHubMix currently has no route to that model at all and
  turns the request away in a fraction of a second, before any model sees your brief. The paid
  version of the same model was turned away the same way, while other models on the same account
  answered. A busy free model looks different there: a 429 «rate limited by provider». The free
  Kimi K3 channel has been failing this way since 2026-10-02. Re-running in a few minutes does
  not help. It will answer again only when AIHubMix restores the route, so read the other
  reviewers' answers in the meantime.

## 1.101.6 — 2026-10-04

The self-test no longer reaches outside its own temporary folder.

- **It never starts the AI command-line tools installed on your computer.** On a machine with
  the tools installed, one run of `selftest.py` started them more than 200 times (each one's
  `--version`, and `codex app-server` to read your Codex quota), and one of them created folders
  in its own home. Every tool is now pointed at a program that does not exist, which is what the
  GitHub test machines always had. The run also got about twice as fast.
- **It never contacts an AI provider.** The run read your OpenRouter balance six times with your
  key. Outbound web requests now go to a dead local address, so nothing leaves the computer;
  local test servers still work.
- **It never edits the kit's own `channels.json`.** One test wrote a fake channel into it and put
  the file back afterwards; if the test was killed in between, the fake channel stayed. It now
  works on a copy in a temporary folder.
- The updates folder can be moved with `MODEL_ORCH_UPDATES_DIR` (for tests, like the existing
  `MODEL_ORCH_UPDATE_STAMP`); the self-test uses it. The end-of-run check now also proves
  `channels.json` and the updates folder are unchanged, and it has a negative control.

## 1.101.5 — 2026-10-04

Fix found by the same review (MiMo v2.6 Flash): an older bug, now closed.

- **A `settings.json` that exists but cannot be read is never written over.** Before, any read
  failure (an antivirus or Claude Code holding the file for a moment, a permission problem) was
  taken for «there is no settings file yet», and `--install-hook`, `--auto-update on` or an
  `--apply` then wrote a new file over your whole Claude Code configuration. Now they refuse and
  say so; try again in a moment. A missing file is still created as before.

## 1.101.4 — 2026-10-04

Hook-hygiene hotfix from a three-model review of 1.101.2 (the dead-hook fix).

- **A working copy in a temp folder keeps its hook**: the clean-up removes an entry only when its file is really gone. Only `--install-hook` still refuses to point a settings file outside the temp folder at a copy inside it.
- **The clean-up also runs when update checks are switched off** - otherwise those users kept the error lines forever. It writes only when an entry is dead.
- Network shares (`\server\share`) are never probed at session start; a temp variable set to a drive root is ignored; settings are written through a unique temp file; `--uninstall-hook` writes through a symlinked `settings.json` too.
- The selftest's own stamp now carries the version, so no child of the run goes to the network.

## 1.101.3 — 2026-10-04

Selftest-only fix for 1.101.2 (the kit's code is unchanged): the check that the update stamp lives under your home folder now judges the default location. 1.101.2 pointed the selftest's stamp into a temp folder, which sits under home on some machines and not on others, so the check failed on all four CI legs.

## 1.101.2 — 2026-10-04

Fix: dead session-start hooks. Review runs are unchanged.

- **Symptom**: Claude Code printed `SessionStart:startup hook error ... can't open file
  ...\Temp\orch-r60-build2-*\...\update_check.py` at every session start (17 lines on one
  machine). **Cause**: running `selftest.py` outside CI installed the update hook into your REAL
  `settings.json` from a throw-away build in the temp folder; the folder was deleted, the entry
  stayed. A child process of the selftest also rewrote the real update-check stamp.
- **The selftest now runs in its own world**: `CLAUDE_CONFIG_DIR` and the update stamp point into
  a temp folder for the whole run (children inherit it), and the run ends with a check that your
  `settings.json` and stamp are byte-identical.
- **`--install-hook` refuses** to point a settings file outside the temp folder at a copy inside it.
- **Self-heal**: a live copy removes dead entries of this hook (deleted copies, copies in the temp
  folder, the old string form) at session start, on `--install-hook` and on `--uninstall-hook`,
  and says so in one line. Other tools' hooks are never touched; a file that changed while it was
  read is not overwritten; a symlinked `settings.json` stays a symlink.
  Off with every other automatic action: `MODEL_ORCH_UPDATE_CHECK=0` (or `CI=1`).

## 1.101.1 — 2026-10-03

`--task` hotfix from a five-model review of 1.101.0. Review runs are unchanged byte for byte.

- **Two mechanical fences** in a task CLI's environment, measured before use: a network
  `git push` fails before it connects (fetch, clone and local pushes still work; off when
  `--allow-remote` names a system), and pip refuses to install outside a virtualenv.
- **The workdir manifest no longer walks out of the workdir**: a junction or symlink is
  recorded, never followed (Python 3.14 walked into a junction), hard-linked files are
  flagged, the cap counts every file, and the copy into `<out>/work` takes every regular file.
- **Tripwire**: attachments, `orchestrate.py` and `channels.json` are hash-checked after a
  task round, and a change is printed in red.
- **No review frame left on a task**: the plan and grok's log no longer claim the review
  safety directive; no UNASKED section is asked of a task; inline attachment notes and the
  diagnostics label are task-aware; the preflight checks the preset the run will load.
- **Task directive wording**: a write is defined by its effect (whatever the method or tool)
  and covers scripts, installs and repositories outside the workdir; files already in the
  workdir are inputs; an unsent remote write is described without credentials and the rest
  of the task still gets done; CHECK must be read-only; report keywords stay in English.
- `--allow-remote` takes ONE quoted `"system: purpose"` per flag (an unquoted value used to
  become one allowed system per word); `--answer-cap` is refused with `--task`.

## 1.101.0 — 2026-10-03

- **`--task`: hand a CLI a task to carry out, not a document to review.** Each channel runs in its
  own workdir (`--workdir DIR`, default under TEMP and copied to `<out>/work/`), reads a worker
  preset (`systems/task.md`) and a TASK DIRECTIVE at the front of the brief (write only in the
  workdir; remote systems read-only unless named with `--allow-remote "<system: purpose>"`, which
  the plan prints), and ends with a TASK REPORT and `TASK-COMPLETE`. The harness writes
  `<CHANNEL>-WORKDIR.json` (what really changed on disk) and never auto-retries a task. Wired for
  Grok Build (with bypass), opencode and MiMo; other kinds are refused by name in the plan.
- Review briefs are unchanged byte for byte: a new selftest pins 21 fingerprints of the review
  payloads measured on 1.100.2 before this change.

## 1.100.2 — 2026-10-03

- **Reviewers that got files with `--attach` are no longer told to skip their shell.** The
  attachment section said "You have no write tools" and "Do not run shell commands on these
  paths" to every CLI reviewer - also to the ones whose shell is on (bypass, or a CLI that always
  runs every tool), while 1.100.0 told Grok the opposite in the same brief. Channels with their
  tools on now get a contract that keeps the material read-only and asks them to verify with
  read-only commands (git, glab/gh, the wrappers the brief names); channels without a shell keep
  the old wording.

## 1.100.1 — 2026-10-03

- **Kimi Code CLI (`kimik3free`) works again.** 1.100.0 added `--auto`, which the Kimi CLI refuses
  next to `-p` ("Cannot combine --prompt with --auto."), so the channel failed at once. The flag is
  gone: Kimi's non-interactive mode already runs every tool without asking (its own docs), so the
  harness now always adds the safety directive to Kimi's brief instead.

## 1.100.0 — 2026-10-03

- **Grok Build reviewers can now actually check the work.** When `bypass_permissions` is on (the
  default for `grokbuild`), the Grok Build CLI channel gets its full toolset: it can read files at
  the paths a brief names, list and search folders, run shell commands (git, glab, gh, ssh,
  python), search the web, fetch pages, and use the MCP servers configured on the machine. Until
  now it had only web search and page fetching, so in code reviews it gave verdicts without
  opening a single file, while the log claimed it had every tool. A few things stay blocked on
  purpose: the paid Firecrawl MCP server, credential files (`.env*`, `.ssh`, `.gnupg`, CLI
  configs), and tools that make no sense in an unattended run (asking the user a question, plan
  mode, scheduled jobs, feedback to xAI, image and video generation). With bypass off, the channel
  stays web-only as before, and the log now says so.
- **Antigravity (agy) is no longer told that its shell is forbidden when bypass is on.** The brief
  said "terminal commands are DENIED" even on runs that allowed them, so agy never ran the
  commands a review asked for.
- **Kimi Code CLI (`kimik3free`) runs in "Never Ask" mode (`--auto`) when bypass is on**, with the
  same safety directive the other bypassed channels get, so its tools run without approval
  prompts.
- **opencode channels now start in a neutral empty folder**, like every other CLI channel. Before,
  they started in whatever folder the panel was launched from, where a CLI can pick up that
  project's instruction files.

## 1.99.2 — 2026-10-03

* **The Kimi Code CLI channel gets the whole brief.** On Windows npm installs `kimi.cmd`, and a
  `.cmd` runs through cmd.exe, which refused any command line over 8,191 characters («The
  command line is too long» — every panel call, since the system preset alone is ~9.3K), cut
  the prompt at its first newline, and expanded `%NAME%` in the prompt into environment values
  before it left the machine. The harness now starts `node <package>/dist/main.mjs` directly;
  past the 32K CreateProcess cap the brief goes to `<out>/<channel>-ws/BRIEF.md` and `-p`
  names it. Measured: a 9.7K multi-line brief reached the CLI whole, `%USERNAME%` literal.
* A provider answer «cannot be served at the moment» now gets a plain-language diagnosis
  (the vendor is out of capacity for that model; re-run that channel later).

## 1.99.1 — 2026-10-03

* **R136 I-3 — `--status` no longer delays the automatic update by a day.** Measured live on
  1.99.0: `--status` read the newest release and reset the daily check clock, but did not record
  the waiting release. The next session start therefore stayed silent and installed nothing for up
  to 24 hours, while `--status` itself promised the update «at the next session start». Now
  `--status` records the waiting release, so the next session start installs it (script install)
  or reports it (plugin install), and only the session-start check moves the daily clock.
* Verified end to end on 1.99.0, against the real GitHub release with Claude Code 2.1.285:
  * the session-start hook installed by `upgrade.py` updated a script install by itself;
  * the person sees «updated automatically: X -> Y» in the interactive window;
  * an install with Claude Code's auto-update on stays quiet and leaves the update to Claude Code.

## 1.99.0 — 2026-10-03

* **R136 — automatic updates, and an update notice that reaches a person.**
  * `update_check.py --auto-update on|off`. Plugin install: Claude Code's own auto-update for the
    `review-channels` marketplace (`autoUpdate` on its entry in Claude Code's `settings.json` — the
    same switch as `/plugin` → Marketplaces → **Enable auto-update**). Script / manual install: the
    session-start hook installs a new release by itself (download, verify, backup, settings kept, no
    doctor; a lock so two sessions never apply at once; a failure is reported and retried the next
    day; log: `~/.claude/model-orchestration.updates/auto-update.log`).
  * `--apply`, the installers and `upgrade.py` switch automatic updates **on** unless you switched them
    off before (that choice is kept) or pass `--no-auto-update`.
  * `update_check.py --status`: one `VERDICT: OK / FAIL` — install kind, newest release, automatic
    updates (including `DISABLE_AUTOUPDATER` & co., which switch Claude Code's whole plugin pass off),
    the session-start hook and whether its Python starts; every FAIL line carries its fix.
  * The release check runs **daily** (was weekly: with several releases a day, a check made just
    before one stayed silent for up to 7 days).
  * The plugin's SessionStart hook no longer needs a bare `python`: `python3 || python || py -3`.
    The script-install hook runs the Python that installed it, by absolute path (exec form, 120 s).
  * The notice now asks the assistant to relay it in one line — additionalContext is read silently.
  * Backups of a script install leave `~/.claude/skills/` (each one was loaded as one more copy of
    this skill) for `~/.claude/model-orchestration.backups/`, newest three kept.
  * INSTALL.md: the team-rollout example's `enabledPlugins` is an object, not a list (that is what
    `claude plugin install` writes, measured on 2.1.285).

## 1.98.0 — 2026-10-02

* **R135 — `prompt_suffix` restored on training-tier channels + stale comments fixed.**
  * `prompt_suffix` data was silently lost from `channels.json` between R34 (2026-08-07)
    and R69 (2026-08-30) during whole-file rewrites before the file was in git. The code
    mechanism (`_system_for()`) was intact — only the DATA entries were missing.
  * Restored to all 5 training-tier channels: `spark13cont`, `ornemotron3ultra` (original
    recipients), `ocspark13free`, `ocmimo26flashfree`, `kimik3free` (added after the loss).
  * Fixed 2 stale comment fields that incorrectly claimed `prompt_suffix` data existed:
    `orspark13cont._added` and `ordeepseekv4pro._no_prompt_suffix_here_on_purpose`.
  * `package.py` strips `prompt_suffix` from the kit (default `distribution=local`) — no
    change to what kit users receive. The shipped `channels.json` will NOT contain the
    suffix text.
  * Selftest 1547/1547 green.

## 1.97.0 — 2026-10-02

* **AGENTS.md — panel-tier reading guidance for AI consumers.**
  * Cheap-panel results (free/lightweight models) produce shorter reviews and can be read
    in the same prompt if the context window has ≥50K tokens remaining.
  * Standard-panel results (expensive reasoning models) write longer reviews — always read
    those after a `/compact` or in a fresh context window.
  * Points to `routing.py` and `--dry-run --panel cheap/standard` for tier membership.

## 1.96.0 — 2026-10-02

* **R133 — new cheap-panel channel: `kimik3free` (new kind `kimicli`).**
  * Coding Kimi K3 Free (Moonshot AI) via Kimi Code CLI v2.1.1. Full K3 model, 1.05M
    context, free on AIHubMix (5 RPM, 100 RPD, 1M TPD). New kind `kimicli` with
    `call_kimicli()` — prompt passed as `-p` argument (not stdin), `--output-format
    stream-json` for NDJSON with `role`/`content` structure.
  * `-m` flag **crashes** (STATUS_STACK_BUFFER_OVERRUN) — model set via `default_model`
    in `~/.kimi-code/config.toml`. `effort: null` (no effort control). `distribution:
    local` — kimi CLI + AIHubMix key not guaranteed on employee machines.
  * New binary resolver `kimi_bin()`, new dispatch entries (main + retry), preflight
    check, `kimicli` added to `KNOWN_KINDS`, `CLI_BINARIES`, `CLI_RESOLVERS`, `cli`
    group. PANEL_EVENTS updated.
  * Live tested 2026-10-02: 8.3s, $0.

## 1.95.0 — 2026-10-02

* **R133 — new cheap-panel channel: `ocmimo26flashfree`.**
  * MiMo v2.6 Flash Free via opencode CLI. No API key needed. Same opencode transport
    as `ocspark13free` (`call_opencode()`, stdin pipe, NDJSON output). Flash is the
    lightweight sibling of MiMo v2.6 Pro (`mimov26pro`). `distribution: local` — the
    kit does not ship this channel (opencode CLI not guaranteed on employee machines).
  * Variants (effort) are **unavailable** on this free model — `effort: null`. The
    `call_opencode()` `if effort:` guard correctly skips the `#variant` suffix.
  * **selftest**: dispatch effort assertion now skips channels whose registry entry has
    `effort: null` (was asserting truthy effort on ALL opencode channels, which would
    fail for this channel). PANEL_EVENTS updated.
  * Live tested 2026-10-02: `opencode/mimo-v2.6-flash-free` answered "OK" in 5.8s, $0.

## 1.94.0 — 2026-10-02

* **R132 — ocspark13free effort fix (two bugs, one channel).**
  * **`effort` corrected from `max` to `xhigh`.** Live test 2026-10-02: opencode
    `#max` variant returns `provider.no-route` for the free Spark 1.3 model.
    `#xhigh` is the ceiling. `supported_efforts` updated: `["xhigh","high","minimal"]`.
  * **`call_opencode()` now appends `#<effort>` to the model string.** Since the
    opencode v1→v2 migration (2026-09-21, `--variant` flag removed), the effort
    parameter was accepted but never passed to the CLI. Every ocspark13free panel
    call since 2026-09-21 ran at opencode's DEFAULT effort, not the registry's.
    Fix: `base_model += "#" + effort` when effort is not None.
  * **selftest**: dispatch probe now checks that effort reaches opencode calls
    (previously checked only for agy and codex kinds).

## 1.93.0 — 2026-10-01

* **R131 — two panel-composition tweaks (the operator, 2026-10-01).**
  * **`agy31pro` is now `explicit_only: true`.** `--panel standard`, `--only cli`,
    `--only agy`, `--only gemini` all silently drop it; only direct naming
    (`--only agy31pro` / `agypro` / `аджипро`) starts it. The plan prints
    `🔴 agy31pro was NOT started` so the drop is visible. Measured: `--panel standard`
    now runs 11 channels instead of 12. The channel stays enabled; the lock is a
    panel-default-off UX gate, not a money gate (Antigravity subscription is flat-rate).
    Rationale: the operator «Давай в cli панели standart отключим по дефолту agy 3.1 Pro Что
    бы ее можно было запустить, только если явно назовут.»
  * **`qwen38maxcli` moved from cheap to standard panel.** Cheap panel is now 4 CLI
    channels: ocspark13free, mimov26pro, agy38flash, grokbuild. qwen still runs on
    `--panel standard` and on `--only qwen38maxcli`. Rationale: xhigh reasoning plus
    tool-use loops stretched self-review past 25 min twice in R128 (F finding);
    standard panel is the right room for a channel we launch rarely.
* **selftest invariant relaxed.** The explicit_only kit-exclusion check at
  `suite_publish_audit` was `rationed <= shipped_excl` (R47 Terra-class absolutism:
  "absence is the only lock that survives naming"). R47 reasoning was explicitly
  about an EXPENSIVE channel where employees could spend real money. For a
  subscription-based cost:mid channel like agy31pro, deleting it from the kit would
  strand kit users who want to name it. Invariant now scoped to `cost: expensive`
  explicit_only channels. Non-expensive explicit_only channels stay in the kit —
  the structural panel-default-off check in `suite_max_depth_and_explicit_only`
  continues to enforce the gate.

## 1.92.0 — 2026-10-01

* **R130 D1 — strip personal QWEN.md + memories from panel qwen calls.** `call_qwencli()`
  now points `QWEN_HOME` at a tmp directory that hardlinks only `settings.json` and
  `mcp-oauth-tokens.json` (no `QWEN.md`, no `memories/`). Qwen's global context lookup
  resolves to this tmp home and finds nothing to pre-pend. Measured 2026-10-01 on
  qwen 0.24.7, model `qwen3.8-max`, trivial "say OK" prompt:
  * Baseline (no `QWEN_HOME`): `input_tokens=61 645`, 24.4 s wall-clock
  * With override:            `input_tokens=37 673`, 13.6 s wall-clock
  * Delta: **-23 972 tokens / call (-39 %), ~11 s saved**. QWEN.md itself was ~14 K
    tokens; `~/.qwen/memories/` auto-memory recall contributed another ~10 K.
  * All 9 non-OAuth MCP servers continue to load (scrapling, crawl4ai, cloakbrowser,
    playwright, jina, firecrawl, github, exa, tavily); the gitlab OAuth server was
    already dead in the baseline and remains dead — unrelated. the operator's daily qwen use
    is untouched: his terminal does not set `QWEN_HOME`, so he gets `~/.qwen` as before.
* New selftest suite `suite_r130_qwen_home_override`: asserts `_qwencli_panel_home()`
  exists and is callable, that `call_qwencli()` wires `env["QWEN_HOME"]` from it, and
  that the helper hardlinks `settings.json` without creating a `QWEN.md`. 7 new checks
  (1493 → 1500).

## 1.91.0 — 2026-10-01

* **New channel: `qwen38maxcli` (R128).** Qwen Code CLI (`@qwen-code/qwen-code` 0.24.7+)
  running Qwen 3.8 Max via an Alibaba Cloud Model Studio Token Plan key
  (`BAILIAN_TOKEN_PLAN_API_KEY`). New kind `qwencli`. Panel: cheap, distribution: local
  (ships with `enabled: false` — needs a vendor key beyond OpenRouter; use the
  `--new-channel` overlay to enable it locally). The cheap panel is now 5 CLI channels:
  ocspark13free, mimov26pro, agy38flash, grokbuild, qwen38maxcli.
* **R128 hotfix — eight panel-driven corrections to `call_qwencli()`:**
  * `--fallback-model` IS passed when the registry carries one (prior claim was wrong —
    the flag exists on qwen 0.24.7, verified live). `channels.json` carries
    `qwen3.8-max-preview` as the default fallback.
  * Env scrub strips `OPENAI_API_KEY`, `OPENAI_BASE_URL`, `OPENAI_MODEL`, `QWEN_MODEL`,
    `DASHSCOPE_API_KEY` before launch (3/3 panel convergence on silent-redirect risk —
    qwen honours stray OpenAI vars and silently answers from the wrong vendor).
  * JSON parser reads stderr as a structured error on empty-stdout failures (previously
    swallowed the signal).
  * Selftest's must-exist tuple now includes `call_qwencli`; schema allows the new kind.
  * Docstring no longer claims `--append-system-prompt`: qwen inlines the system prompt
    into stdin like every other CLI channel; passing the flag would stack on top of
    `QWEN.md`'s ~15K-token project-doc bias.
  * Timeout `25m → 45m` and `--max-tool-calls 50` added (self-review timed out twice at
    1500s on a repo-reading brief).
  * `retryable_stream_death` now fires for qwencli: TIMEOUT and exits 53/55 set
    `finish_reason=error`; structured errors populate `provider_error`. Exits 41 (auth)
    and 130 (SIGINT) do NOT trigger retry.
  * `channel_preflight()` carries a qwen install hint
    (`npm install -g @qwen-code/qwen-code`) matching claudecli's style.

## 1.90.0 — 2026-09-28

* **mimocli safety prompt fix (R126).** `call_mimocli()` was the only CLI channel where
  `--dangerously-skip-permissions` was active but `CLI_BYPASS_SAFETY_PROMPT` was not injected.
  The model ran with full file/shell/web access but received no SAFETY DIRECTIVE steering
  (no-delete rule, three-step backup ritual). Now prepends `_with_bypass_safety(brief, True)`,
  matching the pattern used by claudecli and all other bypassed CLI channels.
* **Proactive MCP discovery hint for CLI channels (R126).** The `mcp_fallback` hint previously
  framed MCP tools only as a fallback for failed page fetches. Now opens with a "Tools and MCP
  discovery" section instructing CLI channels to discover their available tools at the START of
  work and use them PROACTIVELY — not only when a default tool fails.
* **MCP hint added to cclopus46 and ocspark13free.** These two CLI channels had no
  `fetch_fallback_hint_ref` and received no MCP guidance. Now 7 of 8 CLI channels get the hint
  (grokbuild excluded — its MCP gateway is deliberately denied via `--disallowed-tools`).

## 1.89.0 — 2026-09-25

* **HANDOFF.md now names the UNASKED section explicitly (R125).** v4 said "read the ENTIRE
  answer"; sessions still skipped the UNASKED block. Both the English reading-order section and
  the Russian resume prompt now say "including the UNASKED section" by name, plus a negative
  form: "Do NOT read only the answers to your questions." SKILL.md §10 updated to match.
* **No code change to channels.** The UNASKED instruction appended to the system layer (since
  R115) is unchanged — channels already produce the section; the gap was on the reading side.

## 1.88.0 — 2026-09-24

* **`--only <group>` no longer overrides panel exclusion (R124).** Before this fix,
  `--only agy` resurrected `agy31pro` (panel: standard) even under the default cheap panel.
  Now only naming a channel directly (`--only agy31pro`) overrides the panel; a group word
  expands to the panel-eligible members only.
* **routing.py**: `apply_panel` sets `_panel_excluded` flag; `apply_explicit_only` checks it
  alongside `off_by_default`. Direct naming still overrides both.
* **selftest.py**: `group_of()` intersects with `ALL` (default panel set) instead of
  `ENABLED_ANY_PANEL`.

## 1.87.0 — 2026-09-22

* **New channel: `mimov26pro` — MiMo v2.6 Pro via mimo CLI (R122).** Kind `mimocli`
  (12th dispatcher kind). the operator: «mimo code cli поставь первой, а ormimopro как fallback».
  New `call_mimocli()` function with stdin pipe, NDJSON parse (opencode fork), `--variant`
  for effort. Cascades with `ormimopro` (same model, OpenRouter fallback). Added to `mimo`
  and `cli` groups. distribution: local (kit users use ormimopro). bypass_permissions: true.
* **routing.py**: `_tier_note` for mimocli (effort + timeout + metered Xiaomi API),
  `_web_line` for mimocli (agent tools via Xiaomi API), `mimocli` in
  ALLOW_ARBITRARY_MODEL_KINDS.
* **selftest.py**: dispatch probe stubs for `call_claudecli` and `call_mimocli` (missing
  stubs caused the dispatch test to call the REAL CLI, hanging for 300s). R68 census
  bump 11→12. `mimov26pro` in ADDED_TO_CHEAP_SINCE.
* **channels.json**: removed unenforced `spend_guard` from mimov26pro — the mimocli
  transport reports cost only after the call completes (NDJSON `step_finish`), with no
  mid-call stop mechanism.

## 1.86.0 — 2026-09-22

* **System prompts: panel adjudication fixes.** Applied 4 findings from cheap
  panel (3/3 channel convergence): fixed Russian grammar ("на количество" →
  "в количестве"), removed "действия на усмотрение" (overbroad discretion),
  replaced vague "10% probability" threshold with concrete search triggers
  (dates, versions, prices, statuses, deadlines, regulatory acts), removed
  "Adaptive thinking на полном бюджете" vendor jargon. In `legal-research.md`:
  removed "серые" from the alternatives clause per `references/systems.md`
  prohibition — the line now reads "альтернативные, неофициальные варианты"
  without the grey-routes connotation.

## 1.85.0 — 2026-09-22

* **System prompts: Russian amplifier + mandatory web search.** Both
  `base-depth.md` and `legal-research.md` now carry Russian-language directives:
  adaptive thinking at full budget, "серые варианты" (alternative/unofficial
  routes), and "иная информация на усмотрение". The Sources/tools section is
  replaced with a Russian mandatory-web-search block: models MUST search before
  answering verifiable claims, prefer primary sources, and report honestly when
  a page cannot be opened. English citation discipline (provenance tags, two
  layers, "allowed to not know") is retained.

## 1.84.0 — 2026-09-22

* **Б-36: Auto-retry for transient stream deaths.** When a channel fails with a provider
  error (502/503/429), finish_reason=error, or silent death (reasoning delivered but no
  answer text), the panel now automatically retries it ONCE after all other channels
  complete. The failed attempt's billed cost is preserved and added to the retry's total.
  Disable with `--no-panel-retry`. Motivated by ormimopro 502 mid-stream in P227
  (830s, $0.014 billed, 0 bytes answer).
* New module-level function `retryable_stream_death(r)` for detection logic.
* +20 selftest checks (suite_r121_panel_retry).

## 1.80.0 — 2026-09-22

* **Channel renamed: `ormimo25pro` → `ormimopro` (R119).** The old name carried the v2.5
  version number and confused the operator into thinking v2.5 ran instead of v2.6. The new
  name is version-free and won't need renaming on future model upgrades. `ormimo25pro`
  remains a working alias. `--only ormimo25pro` still works; `--set ormimopro=xiaomi/mimo-v2.5-pro`
  still works.

## 1.79.1 — 2026-09-22

* **ormimo25pro reasoning budget 90K → 85K (R118 panel findings).** 3 live runs showed model
  uses 8–11K reasoning tokens regardless of budget ceiling. the operator chose 85K (answer room
  46,072 vs prior 41,072). Panel convergence: 4/4 channels recommended lowering.
* **Pricing note in catalogue:** v2.5-pro currently 30% off on OR ($0.3045/$0.609), so
  v2.6-pro is ~43% more expensive per token in practice, not "same pricing."
* **Measurement data added:** 3 runs (45K/90K/118K budget), reasoning 8–11K each. Canary
  claim `thinking_mode: "extended"` REFUTED by all channels. Single-provider (Xiaomi only)
  risk noted.

## 1.79.0 — 2026-09-22

* **ormimo25pro default model → xiaomi/mimo-v2.6-pro (R118).** Drop-in upgrade: same pricing
  ($0.435/$0.87/M), same context (1M), same completion cap (131K). Now multimodal
  (text+image+audio+video→text), intelligence index 46.3 (was 26 on v2.5). Previous model
  `xiaomi/mimo-v2.5-pro` remains available via `--set ormimo25pro=xiaomi/mimo-v2.5-pro`.
* **Catalogue, labels, notes updated** for the model change; reasoning config unchanged
  (budget-as-ON-switch, measured on v2.5, API shape identical on v2.6).

## 1.78.1 — 2026-09-22

* **SKILL.md: binary-name-is-a-group guidance (R117).** `--only agy` is a GROUP — it returns
  every agy channel, not one. When the user names CLIs individually, the AI should use specific
  channel names for one-per-binary. Prevents two measured failures: ironmemo-web got 5 channels
  (both agy) instead of expected 4; Plugins ironmemo ran a non-CLI channel.
* **Trim: removed `quick` note from `--tier` line** to stay within the 5K-token SKILL.md budget.

## 1.78.0 — 2026-09-22

* **orgrok420 disabled by default (R116).** the operator: «OR Grok 4.20 - по дефолту надо отключить».
  `channels.json` `enabled: true → false`. Only `--only orgrok420` (direct naming) starts it.
* **Selftest: vendor bloc assertions use resolved plan.** After disabling orgrok420, the cheap
  panel has 4 vendors × 1 seat each (post-cascade). The "largest bloc:" line is correctly
  omitted. Assertions now derive from `resolve()` output, not from the raw registry.

## 1.77.0 — 2026-09-21

* **HANDOFF "read the WHOLE answer" instruction (R115 И-4).** HANDOFF.md now tells the reader to
  read unsolicited observations — the highest-value finding in past rounds arrived under "what are
  we missing", not as a direct answer. Added to both the English reading-order section and the
  Russian resume prompt.
* **Anti-hand-rolling rule in SKILL.md §0.0.** "Do not hand-roll channel calls — use
  orchestrate.py." Carried forward from the merged `second-opinion-consult` skill; the three
  failures it names (DNS, non-streaming, zero-search) are real incidents.

## 1.76.0 — 2026-09-21

* **Merge `second-opinion-consult` into this skill (R115 И-3).** Policy rules (Rule A, Rule B,
  cost ladder, sub-agent discipline) now in `references/policy.md`. The former skill is a
  redirect stub. `~/.claude/CLAUDE.md` §Second opinions points here. One skill, no duplication.

## 1.75.0 — 2026-09-21

* **`cli` group (R115 И-2).** `--only cli` selects all 7 CLI-binary channels (opencode,
  claudecli, codex, agy, grokcli kinds). Aliases: cli, кли, консоль, terminal. Structural
  selftest assertion: the group must equal all channels whose kind is a CLI kind.

## 1.74.0 — 2026-09-21

* **R114: model-aware effort clamping for grokcli and codex channels.** `_clamp_effort()`
  already existed for agy channels; extended to grokcli and codex kinds so that `--set
  grokbuild=grok-4.5` auto-clamps effort from `xhigh` to `high` (grok-4.5's ceiling), and
  `--set codex=gpt-5.5` clamps `max` to `xhigh`. EFFORT_ORDER extended from 3 to 6 values:
  `[none, low, medium, high, xhigh, max]`.
* **grokbuild channel → Grok 4.7 / xhigh.** New model released 2026-09-21; supports xhigh
  effort and 500K context. grok420 and orgrok420 unchanged (still grok-4.20).
* **agy31pro moved to standard panel.** The cheap panel now runs only agy38flash as its
  Gemini voice. agy31pro remains available via `--panel standard` or `--only agy31pro`.
* **Codex models carry `efforts` arrays.** GPT-5.5 / 5.6-sol / 5.4 ceiling = xhigh;
  GPT-6-astra ceiling = max. Enables the clamping above.
* **opencode v2 transport fix.** `--variant` removed (no longer accepted); `--auto` added
  for model routing in the opencode CLI.
* **bypass_permissions: true** for all 6 CLI channels (codex, agy31pro, agy36flash,
  agy38flash, grokbuild, cclopus46). Previously only cclopus46 had it.

## 1.73.2 — 2026-09-21

* **Fix: `initial_plan()` was not copying `timeout` from channels.json.** The v1.73.1 fix
  changed channels.json but `routing.py:initial_plan()` never included `timeout` in the plan
  dict. The tier resolver fell back to a hardcoded `120` via `p.get("timeout") or 120`.

## 1.73.1 — 2026-09-21

* **Fix: ocspark13free timeout 120s → 40m.** The opencode CLI channel was the only CLI
  channel with a 120-second timeout. Measured in UF6b (Plugins ironmemo, 2026-09-21):
  grokbuild answered in 159s, agy38flash in 230s, but ocspark13free was killed at 120s
  on the same brief — zero output. All other CLI channels already have `"timeout": "40m"`.
  🔴 **INSUFFICIENT** — the value was changed but never read; see 1.73.2.

## 1.73.0 — 2026-09-20

* **Kit-Б-12 SNAPSHOT: historical-URL classifier (task #21, R109).** New
  `citecheck.is_snapshot_url(url)` returns `{"kind", "year", "date"[, "congress"]}`
  or `None` for URLs that point to a frozen-in-time capture rather than the
  current source. Twelve kinds, all regex-only, no HTTP:
  `wayback`, `archive-today`, `archive-today-short`, `govinfo-cfr`,
  `govinfo-uscode`, `govinfo-statute`, `govinfo-fr`, `govinfo-plaw`,
  `govinfo-bills`, `ecfr-dated`, `perma-cc`. The `SNAPSHOT_KINDS` frozenset
  is exported so downstream code can iterate exhaustively.
* **Scope split with Kit-Б-10** (`ground_classify.py`), documented in that
  file's SCOPE section since v1.71.0: Б-10 answers «does the quote appear in
  the body we hold» (text similarity, potentially fuzzy). Б-12 answers «is
  this URL a historical snapshot» (URL string, deterministic regex). Kept in
  separate homes because the mechanisms and failure modes are different.
* **Standalone CLI**: `python citecheck.py --answer FILE --snapshot` prints
  per-URL classification with year/date/congress. Composes with
  `--resolve-urls`. No event log needed.
* **`snapshot_urls_in_answer(text)`** scans all URLs in an answer, returns a
  list of hits deduplicated by `normalise(url)` (host+path lowered, tracking
  params ignored). `summarize_snapshots(hits)` renders «3 snapshot(s):
  wayback=2, govinfo-cfr=1» for reports. `report_snapshots(hits)` prints per-URL
  detail plus the summary and a reminder that a snapshot is a frozen page.
* **orchestrate.py wire (advisory only)** in `call_oai_reviewer` right after
  `_cite_check`: if any citation classifies as a snapshot, one line is added
  to `note` naming the count, the kind tally, and «compare with the live page
  if today's text matters». Wrapped in `try/except` so classification cannot
  affect a paid call — same fail-safe policy as Б-9/Б-10.
* **What Б-12 will NOT do** (matches the design invariants named in the
  citecheck.py block comment): fetch anything; claim a URL is fabricated
  because it does not match a snapshot pattern; flip the exit code of the
  harness. A non-snapshot URL is treated as «current», which is the right
  default — most legitimate URLs are not snapshots.
* **Permalinks are deliberately NOT snapshots.** `govinfo.gov/link/uscode/8/1158`
  resolves to the current text and looks equally official to a reviewer.
  `ecfr.gov/current/...` is the LIVE view. `federalregister.gov/documents/YYYY/...`
  is the current version of a document dated by publication (not archived).
  All three return `None`, which is the correct answer.
* **Selftest deltas**: +34 R109 pins in `suite_r109_snapshot_classifier` —
  positive cases for all 11 kinds (25 pins covering year/date/congress
  extraction and mirror-domain equivalence for archive.today), negative cases
  (7 pins: current-eCFR, permalinks, wrong-domain lookalikes, malformed URL
  survives), aggregation (2 pins: `snapshot_urls_in_answer` order preservation
  + dedup), and export contract (`SNAPSHOT_KINDS` enumerates exactly what
  `is_snapshot_url` can return).
* **New reference doc**: `references/snapshot-classifier.md` — one-page
  summary of what each kind means, why permalinks are not snapshots, and how
  to read the advisory note. Deliberately not in SKILL.md (the 5 000-token
  budget is precarious after R103).
* **No API breakage.** citecheck.py's existing `probe_url` / `resolve_wrapper`
  / `report_url_resolution` and orchestrate.py's `_cite_check` are unchanged.
  A caller that ignores Б-12 sees identical behaviour to v1.72.1.

## 1.72.1 — 2026-09-20

* **Kit-Б-10 Ф3.5 hotfix (R106 postmortem → R107 drop).** R106 live-verify on
  `ormimo25pro` measured that two of the four v1.72.0 fixes never fire on
  production data: F-3 (weighted topic-overlap W-secondary) and — as gold
  gap — F-4 was correct but its R104 gold row was itself a gold-error. This
  release drops the F-3 rule branch and updates the approach string to what
  the code actually does. F FPR stays 0/180 on the R101+R80 corpus by
  construction (drop cannot create a new false alarm).
* **F-3 rule branch REMOVED** (`ground_classify._classify_unseen_bytes`).
  R106 measurement on R101 real bodies: (a) the predicate
  `max_sim < _SIM_LOW AND tov < _TOPIC_HIGH` was blocked for r101-4 by the
  measured `tov=0.615 > TOPIC_HIGH=0.4`; and (b) the `intersect_w / total_w`
  formula returns `1.0` whenever every quote-word is present in the body
  (measured tov_w=1.0 for r101-2, 0.523 for r101-4 wrong-URL). R104 §5/§6
  predicted `tov_w ≈ 0.2` for r101-4 by mental math — off by 2.6×. Fixing
  either the predicate or the formula requires a fresh calibration corpus of
  2-3 production OR-rounds; that is out of scope for a hotfix. The function
  `topic_overlap_weighted` and the constant `_TOPIC_WEIGHTED_W` are RETAINED
  as an inert reference for a future Ф3.6 redesign.
* **F-4 short-quote substring escape hatch UNCHANGED**. R106 measurement
  showed the R104 gold row for F-4 (r101-2 «alias for terminate()» presumed
  paraphrase of `cpython/subprocess.py`) was itself a gold-error: the phrase
  is absent from all 5 fetched bodies AND from the raw
  `raw.githubusercontent.com/python/cpython/main/Lib/subprocess.py` source.
  The quote is a MODEL-FABRICATED sentence, not a paraphrase. F-4 branch
  returns `False` correctly, so AMBIGUOUS is the correct answer. No code
  change.
* **Approach string is now honest**: `stdlib-tfidf+f1a+f1b+f4`. Previously
  `stdlib-tfidf+f1a+f3+f4` promised F-3 that never fired. R107
  approach-negative pin verifies the string does not contain `f3`.
* **Selftest deltas**: +3 R107 pins (F-3-drop, F-3-branch, approach-negative),
  1 old F-3 W-secondary rule pin rewritten, approach-string pin now names
  `f1a/f1b/f4`. Shipped selftest: 1352/1352 (from 1350 at v1.72.0).

## 1.72.0 — 2026-09-20

* **Kit-Б-10 Ф3 fixes (R104 calibration → R105 release).** Four fixes on top of
  v1.71.0 grounding classifier, motivated by the R47/R61/R80/R101 calibration
  corpus (8 answers, 180 quotes, 11 signal). Target: P/W/T/D recall 100% on the
  gold set while F FPR stays 0%. Approach string now records the active fixes:
  `stdlib-tfidf+f1a+f3+f4`.
* **F-1a mid-path URL truncation** (`ground_classify.is_url_truncated`). A new
  frozenset `_KNOWN_LONG_SLUG_HOSTS` (ecfr / govinfo / federalregister /
  law.cornell / uscis / supremecourt, both `www.` and bare) flags a URL as
  truncated when the last path segment is 1-3 characters. Motivated by
  r80-mimo-solo-1 gold: `ecfr.gov/current/title-8/cha` is `chapter-I/...` cut
  mid-path. Narrow list on purpose — random hosts (`github.com/a/b`) stay safe.
* **F-1b cite_check_map wiring** (in `orchestrate.py` Б-10 integration block).
  Builds the map from opened URLs (`LIVE` by construction) + bounded
  `citecheck.probe_url` HTTP probes for UNSEEN-URL quotes whose URL is NOT in
  opened (cap 5 per channel). Ловит r101-3 gold: model mistyped
  `learn.microsoft.com/.../stream-io` (real path `stream-i-o`) → 404 → D. Opt-in
  `GROUND_CITE_CHECK=0` disables the HTTP probe half.
* **F-3 weighted topic overlap as W-secondary** (`ground_classify.topic_overlap_weighted`
  + new rule in `_classify_unseen_bytes`). New IDF-like metric collapses
  ubiquitous body terms; when it is below `_TOPIC_WEIGHTED_W = 0.30` AND max_sim
  is low AND uniform overlap is under HIGH, we classify as W-secondary rather
  than AMBIGUOUS. Motivated by r101-4 gold (uniform=0.615 inflated by generic
  subprocess terms; weighted ≈ 0.3; distinguishing words absent). Uniform
  `topic_overlap` unchanged — F-3 is a SECONDARY signal, primary matrix runs
  first.
* **F-4 short-quote substring escape hatch** (before AMBIGUOUS in
  `_classify_unseen_bytes`). If `len(quote) <= _SHORT_QUOTE_LEN = 60` AND
  `normalize(quote) in normalize(body)`, promote AMBIGUOUS → P. Motivated by
  r101-2 gold ("an alias for terminate()", 24 chars, max_sim=0.076 despite the
  exact phrase sitting in cpython/subprocess.py).
* **Regression fixtures** in `suite_r104_calibration_regression`: 4 positive
  gold-row pins (r80-mimo-solo-1 T, r101-2 P, r101-3 D via kwarg, r101-4-class
  W-secondary), 6 negative pins (F-1a narrow scope, F-3 no false W on
  distinctive quotes, F-4 no false P on long quotes / no substring), and
  the F FPR invariant. `R103 (7c)` widened to `in ("F", "W")` since F-3
  broadens W scope — both are actionable "reject citation" verdicts.

## 1.71.0 — 2026-09-20

**Kit-Б-10 Ф1 SEMANTIC: grounding classifier — semantic layer atop Б-9 byte-check.**

Where Б-9 answers "is this quote in the bytes we hold for the claimed URL",
two UNSEEN-BYTES answers can mean fundamentally different things — legitimate
paraphrase (model reformulated a real page statement), wrong-URL attribution
(real quote attributed to the wrong page), or fabrication (invented content).
Similarly two UNSEEN-URL answers can be truncated (R44 vendor-corrupts),
fabricated 404, or unfetched-but-live. Б-10 assigns one of **11 grounding
classes** to every Б-9 line so a reviewer sees the action, not the mechanism:

    V verified verbatim         N near-verbatim               P paraphrase
    W wrong-URL attribution     F fabricated content          T truncated URL
    D dead / fabricated URL     U unfetched-but-live URL      S short-unverifiable
    X no-URL                    AMBIGUOUS (safety-net for middle-range signals)

**Approach F Hybrid, default only in v1.71.0.** stdlib TF-IDF cosine gives
`max_sim` between the quote and each body sentence; asymmetric containment
(`|quote_words ∩ body_words| / |quote_words|`) gives `topic_overlap`. R102
design proposed Jaccard which fails on long bodies (198 KB cpython source →
Jaccard 0.001 even for on-topic quote — denominator dominated by body size).
Containment answers "are the quote's words on this page" and is body-size
independent. Thresholds SIM_HIGH=0.5, SIM_LOW=0.2, TOPIC_HIGH=0.4,
TOPIC_LOW=0.15 — hypotheses; Ф2 calibration will measure and adjust.

**FP-tolerance policy** (the operator: "false alarm worse than a miss"):
  * Exit code always 0 (advisory).
  * F requires TWO independent LOW signals — never one alone.
  * W requires an EXPLICIT topic mismatch.
  * Middle-range signals → AMBIGUOUS.
  * Ф2 will measure F FPR; if >3 %, widen AMBIGUOUS, do NOT tighten thresholds.
  * Truncation heuristic stays narrow (7 known-brand `.co` hosts) — false T
    ("we called your intact URL corrupted") is worse than a missed one.

**Opt-in modules deferred to Ф3.** Env vars `GROUND_EMBEDDINGS`,
`GROUND_LLM_VERIFY`, `GROUND_WAYBACK` are recognised — they announce
"not yet integrated in v1.71.0" in the sidecar approach line and fall back
to the default. Ф2 calibration on real corpus will decide which are worth
wiring; the alternative (shipping stubs) would be dead code until then.

**Kit invariant preserved.** `ground_classify.py` imports only stdlib
(`collections`, `math`, `re`, `unicodedata`, `os`, `argparse`, `json`,
`pathlib`, `urllib.parse`) — no torch, no numpy, no sentence-transformers.
The kit ships to employees under any Python 3.9+.

**Integration.** `orchestrate.py:call_oai_reviewer` runs Б-10 right after Б-9
in the same try/except pattern — if Б-10 raises for any reason, the sidecar
falls back to Б-9's own format. The `note` line reads
`QUOTE-VERIFY (Б-9+Б-10)` on success, `QUOTE-VERIFY (Б-9)` otherwise.
Backward-compatible: an older `orchestrate.py` without Б-10 keeps working
against a v1.71.0 install because the ground_classify import lives inside
a try/except ImportError block.

**New selftest.** `suite_r103_ground_classify` — 40 pins covering the
tokenizer + abbreviations, content-word extraction (bilingual English +
Russian), asymmetric containment (with body-size-invariance assertion),
TF-IDF + cosine, URL truncation heuristic, the full rule matrix
(P/W/F/T/D/U/AMBIGUOUS), all 11 grounding classes, R101 gold-set fixtures,
`classify()` end-to-end with production-form tuples, sidecar rendering,
opt-in env var recognition, and the stdlib-only import guard.

**Standalone CLI.** `python ground_classify.py --answer ANSWER.md
--fetches-dir DIR --opened-urls-json LIST -o SIDECAR.md` runs Б-10 against
any answer + fetches pair. Exit code always 0.

## 1.70.0 — 2026-09-20

**Kit-Б-9 Ф3: calibration fixes + a silent production-integration bug fixed.**
R99 calibration of the Ф1 tool measured 5 FPs on a 7-answer corpus (170
quotes, 9 with a byte-level verdict). All 5 FPs came from a single class —
normalizer and extraction misses, not the fuzzy threshold. Ф3 closes all 5
AND restores an integration that had been silently broken since 1.69.0.

* **F-A (critical).** `quote_verify._norm_url_for_set` now accepts
  `(host, path)` tuples in addition to URL strings. `call_oai_reviewer`
  passes `opened_urls=opened`, where `opened` is a list of tuples
  pre-normalised by orchestrate.py's own `_norm_url`. The tuple branch
  was missing, `.rstrip()` crashed on tuple, the enclosing
  `except Exception` in the caller swallowed it silently, and **no
  `.quote-verify.md` sidecar was written from a real production run in
  1.69.0** — only from calibration scripts that happened to pass strings.
  Class: "prose promises what code doesn't do".

* **F-1 (whitespace-in-parens).** eCFR and similar gov docs mark up
  section letters as `<em>v</em>`; our HTML strip leaves `( v )` where
  the model quotes `(v)`. F-1 adds
  `re.sub(r"\(\s+([A-Za-z0-9]{1,4})\s+\)", r"(\1)", t)` to the
  normalizer, restricted to 1-4 alnum tokens so `( see p.5 )` and
  `( 12345 )` stay untouched.

* **F-2 (backticks).** Models writing code-inline prose quote
  identifiers as `` `TerminateProcess()` `` (markdown). F-2 strips
  backticks in the normalizer BEFORE `_QUOTE_MAP` — symmetric on both
  sides, so any rare lone-grave-as-apostrophe case cancels out.

* **F-3 (dedup).** `> "X"` shape hit both Rule 2 (block quote, keeps
  outer `"`) and Rule 1 (quoted, drops `"`), producing two candidates
  for the same passage. The calibration report proposed
  `(normalize(quote), url)` as the dedup key, but that does NOT close
  the class — normalize does not strip outer wrap chars. R100 uses
  `(normalize(quote).strip("\"' "), url)`, which collapses `"X..."`
  and `X...` symmetrically.

* **F-6 (UNSEEN-BYTES ambiguity).** `[UNSEEN-BYTES]` had four possible
  reasons under one message. New `_body_status` helper names them
  apart in the sidecar `detail`: file missing / file empty / OS error /
  fuzzy did not find. Only the last, with substantial non-empty body,
  reads as a real alarm. `_load_body` now returns None for a 0-byte
  file so the "empty" branch is reached instead of "not found in 0
  chars — possible fabrication".

**Measured effect on the R99 corpus** (production-form tuples): NEAR-MATCH
2 → 0, UNSEEN-BYTES 4 → 0, n_quotes 170 → 158 (F-3 dedup). Precision on
alarms that can be judged: 4/9 (44.4%) → 4/4 (100%). Fabrication detection
is unchanged — the fuzzy threshold `min(3, n*0.02)` stays deliberately
narrow to catch vendor-corrupts cases like R44's `208(a)(2)(D)` →
`208(a)2)(D)` (1 char in 20).

**New selftest**: `suite_r100_calibration_fixes` — 26 pins across F-A (6),
F-1 (7), F-2 (4), F-3 (3), F-6 (3), and end-to-end regression on the real
R99 panel-test corpus (3, skipped gracefully when the corpus is absent).

## 1.69.0 — 2026-09-20

**Kit-Б-9 Ф1: byte-check quotes against pages we fetched.** New
`quote_verify.py` beside `citecheck.py`, wired into the OR-channel fetch
loop (`call_oai_reviewer` — the `openrouter` and `oai` kinds). Advisory
tool, never fails a run. Compares each quotation in the answer against
the BYTES we hold from the cited URL, in three layers cheapest first:

1. **URL provenance.** If the claimed URL is not in this channel's
   opened_urls set, the quote could not have come from that page —
   `[UNSEEN-URL]`. Set-membership, free.
2. **Normalized byte match.** Reads the persisted cleaned-text from
   `<rundir>/<cname>.fetches/<slug>.txt` (written by the new prep-step
   in the fetch loop), normalizes both sides (Unicode NFC, whitespace
   runs, curly quotes → straight, ligatures → letters, NBSP → space,
   zero-width removed, `…` → `...`), tries exact substring, then fuzzy
   via SequenceMatcher-anchored capped Levenshtein — threshold 2% AND
   ≤3 absolute chars. Fires `[VERIFIED]` / `[NEAR-MATCH]` (with a
   `diff:` line + `kind=` classification) / `[UNSEEN-BYTES]`.
3. **Short-quote guard.** Quotes ≤ 25 chars normalized are marked
   `[SHORT-UNVERIFIABLE]` — a 3-word phrase matches a random 400 KB
   page too often to say more than that.

Output: sidecar `<CNAME>.quote-verify.md` next to each answer with
extractable quotes, plus a one-line summary in `notes` and a new
`quote_verify_summary` / `quote_verify_counts` on the channel record.
Never changes an exit code; never overwrites the answer.

Covers the two error classes we have real history for:

- **(a) fabricated** — quote written from memory. Either the URL was
  never opened (`[UNSEEN-URL]`) or the text is not on the page
  (`[UNSEEN-BYTES]`).
- **(c) vendor-corrupts** — R44 (2026-08-15): a MiMo asylum review
  arrived with 35 `(` characters simply missing — `INA § 208(a)(2)(D)`
  delivered as `INA § 208(a)2)(D)`. The `[NEAR-MATCH]` diff-view names
  the punct-only change (`kind=punct-only`), so a reader can tell
  vendor corruption from fabrication.

Deliberately **out of scope** for this release:

- **(b) kim-inverted** — quote's words present on the page but the
  surrounding claim inverts the meaning. Requires semantics; that is
  Б-10 (task #21), a separate iteration.
- **CLI channels** (agy, codex, grokcli) — they fetch through their
  own infrastructure, we hold no bytes on our disk, so byte-check is
  structurally impossible. `citecheck` still covers their URLs.
- **Distinguishing "page updated" from "vendor corrupted"** — both
  land as `[NEAR-MATCH]`. Our bytes are a snapshot at fetch time; we
  do not re-fetch to compare against live web.

FP-tolerance policy («ложное срабатывание хуже пропуска»):

- Exit code is **always 0**. Advisory tool.
- Short quotes never FAIL, only `[SHORT-UNVERIFIABLE]`.
- `[NEAR-MATCH]` is a question with a diff, not an accusation.
- `[MEMORY]`-tagged quotes are skipped entirely (the model has already
  said "not from a page").
- Ф2 calibration will measure FPR on the r80-panel-test corpus; if
  >5%, the fix is to widen the NORMALIZER, not loosen the fuzzy
  threshold. Loose thresholds hide vendor corruption, which is the
  whole point of the tool.

Persist policy: cleaned-text (what the model saw), NOT raw HTML — the
point is byte-identity with the model's view, and cleaned is 3–4× less
disk. `runs/` is already `.gitignore`d. PII scrubbing on persisted
bytes is a Ф2 open question (scrubbing would break the byte-match
VERIFIED path for legitimate quotes containing PII names, so it needs
weighing against the disk-exposure risk).

Fetches directory layout: `<rundir>/<cname>.fetches/<slug>.txt` (flat
per-channel dir, consistent with existing `<cname>.progress.log` /
`<cname>.events.ndjson` naming — not the nested `<cname>/fetches/`
form the design first sketched).

The full algorithm, its FP-tolerance policy and Ф2's open questions
live in `references/quote-verify.md`. Selftest: `suite_r98_quote_verify`
adds 52 pins across normalization (11), fuzzy match (5), diff
classification (4), quote extraction (6), end-to-end integration
hitting all five statuses in one answer (16), FP-tolerance edge cases
(2), slug determinism (3) and wiring assertions on `orchestrate.py`
(6). Source selftest 1253 → 1305 pins.

## 1.68.0 — 2026-09-19

R83 audit §Н-12 closed: `--allow-stale-prices` on `premium_panel.py` lets a
premium call proceed past a snapshot's `_valid_through` date. Before this
release the escape hatch existed only inside `prices.py` (a `allow_stale=True`
kwarg on every price loader), was recommended verbatim in the refusal message
(«pass `allow_stale=True`»), and was **unreachable from the CLI** — a call
plan for `--mode dry` (nothing is spent) would still `SystemExit` and the
message pointed to a switch nobody could actually set.

First real deadline is `openai/gpt-5.6-sol-pro:batch` `_valid_through =
2026-11-21` (~2 months from ship); Google `_valid_through = 2026-12-31` on
`gemini-3.1-pro-preview` and `gemini-3.8-flash` follows. Reason not to
auto-extend: the vendor did announce a change past those dates, and silently
proceeding on numbers that are known to be stale is exactly the
silent-billing failure mode the operator's operating rules forbid.

* **New CLI flag `--allow-stale-prices`** on `premium/premium_panel.py`
  (`action=store_true`, default `False`, safe by design). When set, both the
  discount gate and the worst-case arithmetic pass `allow_stale=True` through
  to `prices.py`, which prints a WARNING to stderr and continues instead of
  `SystemExit`. Recommended shape is `--mode dry --allow-stale-prices` — for
  answering «what would this run cost today» without re-capturing prices; use
  for `--mode submit` only after verifying the vendor's current numbers out
  of band.
* **`worst_case_usd` and `discount_gate` gain an `allow_stale=False` keyword.**
  All four kind branches (`or-batch`, `openai-batch`, `google-batch`,
  `flex-openai`) pass the value into the corresponding `prices.py` loader
  (`or_batch`, `openai_direct` at both `batch` and `flex` tiers,
  `google_batch`). Signature-preserving: default `False` keeps every existing
  caller behaviour identical.
* **`prices.py._guard` refusal message now names the CLI flag** as well as
  the kwarg («or `--allow-stale-prices` on premium_panel.py»). The R83 audit
  found the message advertised an escape hatch that had no CLI wiring; the
  wiring now exists and the message now points at it.
* **New selftest suite `suite_r96_allow_stale_prices_cli`** (36 pins) covers:
  the argparse flag exists as `action=store_true`; both function signatures
  accept `allow_stale` with default `False`; all four kind branches in both
  functions pass `allow_stale=allow_stale` (not a bare kwarg default); the
  `main()` body passes `a.allow_stale_prices` into both callers (extracted by
  `\ndef ` boundary rather than a byte-cap, per R95 lesson); and integration
  through a fake `PR` module that raises `SystemExit` unless
  `allow_stale=True` — for each of the four kinds, without the flag both
  callers raise, with the flag both return normally.

Class trap avoided: no attempt at «auto-detect stale past N days → warn
silently», per the operator's problem framing («риск silent-billing на неверных
ценах»). The flag is opt-in on purpose.

## 1.67.0 — 2026-09-19

Kit-Б-11: `call_codex` now surfaces the vendor's own reason for a refusal.

Measured R94 the same day (`#44` criterion 6 paid probe, cost $0 on the codex
subscription): a call with `--set codex=gpt-9-nonexistent-r91` — a slug the
vendor does not accept — was answered by the codex CLI with a 5-line JSONL
progress log whose last two frames carried an HTTP 400 body verbatim
(«The 'gpt-9-nonexistent-r91' model is not supported when using Codex with a
ChatGPT account.»). The harness printed only `EMPTY OUTPUT (exit=1)`; a reader
had to open `CODEX.progress.log` by hand to learn WHY the call failed. That is
exactly the shape the R48 «readable artifacts» and R55 «report the FIRST error»
findings name.

* **New helper `_extract_codex_vendor_error(progress_path)`** reads the codex
  progress-log JSONL and, when a `turn.failed` frame is present, extracts the
  `error.message`, best-effort parses it as an OpenAI-shape body (nested JSON
  string) to lift the HTTP status and the human `error.message` out, and
  returns a `vendor said (HTTP <status>): <text>` line (truncated to ~200
  chars of the human text plus an ellipsis). When there is no `turn.failed`
  but a top-level `type=error` frame exists (e.g. the CLI was killed before
  its final frame), that is used as the fallback. A telemetry reader must
  never raise: OSError, invalid JSON, missing fields all silently return
  `None` — the same contract `_parse_codex_events` holds and for the same
  reason.
* **`call_codex` calls the new helper**, gated on `p.returncode != 0`, and
  appends the result to the per-channel `warnings` list. Success paths stay
  silent — no false-alarm-shaped line for a call that actually returned. The
  existing `EMPTY OUTPUT (exit=%d) …` warning stays; the new line adds the
  vendor's own words next to it, so the user no longer has to open the log.
* **`item.completed` with `item.type == "error"` is deliberately NOT
  surfaced.** That frame is the CLI's own local pre-warning about missing
  fallback metadata («Model metadata for `<slug>` not found. Defaulting to
  fallback metadata; this can degrade performance») and confusing it with a
  vendor refusal would print an alarming line for a call that then succeeded
  (measured R94: the same run carried both an item.completed metadata warning
  AND the vendor's HTTP 400 — they mean different things).
* **New selftest suite `suite_r94_codex_vendor_error_surfacing`** (21 pins)
  covers: the exact R94-verbatim progress-log body → parsed with HTTP 400 +
  vendor text; item.completed pre-warning alone → returns `None`; top-level
  error without turn.failed → used as fallback with HTTP 429 parsed; non-
  existent path / `None` path / empty path / empty file → all `None` without
  raising; non-JSON lines interleaved (Rust MCP transport noise) → do not
  stop the parse; plain-string vendor message → surfaced without inventing
  an HTTP status; 500-char message → truncated to ≤ 250 chars with `...`;
  malformed inner JSON → falls back to raw text without raising; prose-check
  that `call_codex` actually wires the helper, gates on `returncode != 0`,
  and appends the resolved value into `warnings`.

Fixture progress log in the suite is a byte-for-byte copy of the R94 paid
probe output (`D:/Claude Code/runs/r94-criterion6-probe/CODEX.progress.log`),
so any regression in codex-cli's own JSONL shape fires here first.

## 1.66.0 — 2026-09-19

Six fixes for the premium panel breakage observed 2026-09-14 (R92). The
operator's real batch on `solpro` completed in 3 h 45 min while the poller
declared it dead after 20 minutes and the next session read the empty
`.parsed.json` as a failed lane. The fixes make an alive-server-side batch
distinguishable from a failed one at every hand-off point, and stop three
other silent shapes in the same tree.

* **`gemini-3.7-flash` → `gemini-3.8-flash` on the premium flash CANARY seat
  and the direct-Google Flash channel** (`F-0`). Live probe of
  `GET /v1beta/models/gemini-3.8-flash` on `GEMINI_API_KEY` returned 200 with
  the identical capability surface (input/output token limits, all four
  `supportedGenerationMethods` including `batchGenerateContent`, `thinking`).
  Five places updated in one pass: `channels.json` (channel key
  `goog37flash` → `goog38flash`, model, label, aliases, backward-compat alias
  kept), `premium/premium_panel.py` (docstring, `DEFAULT_LANES` flash lane),
  `premium/models_snapshot.json` (new `google_direct.models.gemini-3.8-flash`
  block, new `openrouter.models.google/gemini-3.8-flash` block with `:batch`
  variant, `_source` note dated 2026-09-19), and the `gemini` and `direct`
  groups in `channels.json`. Prices in the snapshot are labelled INHERITED
  FROM 3.7 pending the first paid batch — reconcile against the billing
  dashboard before quoting a 3.8-flash cost figure.
* **`poll_loop.py --max-minutes` default 20 → 240** (`F-1a`). The 20-minute
  cap declared solpro dead at 5% of its actual runtime. The 11-second
  `--max-sleep` politeness cap stays in place (machine-wide rule); only the
  overall deadline moves. The exhaustion banner now points at the sidecar
  files below and includes the rundir path in a copy-paste-safe form.
* **`batch_one.py` writes a `<tag>.still-running.json` sidecar at every
  submit and every non-terminal poll** (`F-1b`). Records `_status:
  "STILL_RUNNING_SERVER_SIDE"`, `batch_id`, `lane_kind`, `created_at_utc`,
  `attempts`, `last_status_body`, `completion_window_hours`,
  `estimated_deadline_utc`, and — the load-bearing field — a `resume_command`
  a cold AI session can copy-paste to poll again, and an
  `interpretation_note` that spells out "THIS IS NOT A FAILURE. The batch is
  ALIVE on the vendor's server." So a session that opens the rundir cold and
  sees no `.parsed.json` can distinguish alive from dead by reading one file.
  `_finish()` clears the sidecar on any terminal outcome (parsed or failed)
  so a stale sidecar next to a fresh `.parsed.json` can never mislead the
  aggregator. Atomic write via `os.replace`.
* **`aggregate_findings.py --pending NAME=path/sidecar.json`** (`F-1c`).
  Renders lanes with a live sidecar as ⏳ PENDING rows (not ❌ FAILED),
  adds a `## Pending lanes (batch still running server-side)` section at the
  very top of the report, and prints the `resume_command` for each pending
  lane so a cold session can copy-paste. Aggregate exit code stays 0 when
  the only missing lanes are pending — pending is not failure.
  `premium_panel.py --mode collect` now walks lanes, and for each lane
  without a `.parsed.json` checks for a `.still-running.json` sidecar and
  passes `--pending` accordingly; only lanes with neither file are reported
  as `no parsed output AND no still-running sidecar`.
* **`flex_lane.py` retries HTTP 429 only, wrapped around the single
  `PFW.post()` call site** (`F-2`). Max 3 attempts, wait parsed from the
  vendor's `error.message` regex `try again in (\d+(?:\.\d+)?)s` (fallback
  60 s), total wait capped at 300 s. Every OTHER status (200/400/500)
  returns on the first attempt — the no-auto-retry-on-billable invariant
  holds for everything except non-billable throttling. Every attempt is
  saved to `<tag>-429-attempts.json` in the rundir when at least one 429
  happened, so the operator can audit retries after the fact.
* **`batch_one.py` extracts `finishReason` and writes it verbatim into
  `_finish()`** (`F-3`). OpenAI/OR chat completions:
  `choices[0].finish_reason`. Google `batchGenerateContent`:
  `candidates[0].finishReason` (`STOP`, `MAX_TOKENS`, `SAFETY`, `RECITATION`,
  `MALFORMED_FUNCTION_CALL`, `OTHER`, `FINISH_REASON_UNSPECIFIED`). Written
  into `parsed[0]._finish_reason` when we have text and
  `failures[0].finish_reason` when we do not — the previously opaque
  `{"reason": "no text in result"}` becomes
  `{"reason": "no text in result", "finish_reason": "MALFORMED_FUNCTION_CALL"}`
  and the aggregator can name the failure mode. Backwards-compatible: the
  generic `reason` field is preserved.

New selftest suite `suite_r92_premium_panel_fixes` — 39 pins across the six
fixes. Live-tests the sidecar shape by driving `_write_still_running` and
`_finish` from a temp directory, live-renders an aggregate report against a
synthetic sidecar, and asserts the wire-level pins (single `PFW.post` call
site inside `_retry_429`, `finish_reason` in `_finish` signature, etc.).

## 1.65.0 — 2026-09-14

Two escape hatches for the case #44 was about — a model the release does not
know — so a user does not have to edit the shipped `channels.json` (the file
the next update wipes) to try one.

* **`--set <chan>=<unlisted-slug>` is now accepted as a HYPOTHESIS on
  network-API kinds.** Since 1.0 the flag refused any slug not in the channel's
  `models` table with the advice «Add it to channels.json rather than passing
  it here» — advice that pointed at a file inside the folder an update
  replaces. The workflow «paid vendor 4xx is the real test of an unknown slug»
  could not even be tried without editing the shipped tree first. From now on,
  when the channel's `kind` is one of the network-API kinds — `http`, `codex`,
  `openrouter`, `oai`, `xai`, `gemini`, `claudecli`, `grokcli` — the slug is
  accepted, the plan carries a 🔴 line saying `label / data_policy = UNKNOWN
  (vendor default terms apply)` naming both escape hatches, and `--dry-run`
  shows this state free of charge; a paid call is the honest test — a 4xx
  from the vendor means the slug does not resolve at that endpoint. For CLI-
  fixed kinds (`agy`, `opencode`, `hermes`) the refusal stays but its advice
  now points at `--new-channel` instead of `channels.json`. `_decorate`
  stamps `model_label` with `[HYPOTHESIS]` and `data_policy` with `UNKNOWN
  (vendor default terms apply)` so the plan reads honestly for hypothesis
  slugs even after routing has finished.

* **`--new-channel NAME:KIND:SLUG` writes a new channel to your overlay and
  exits.** New self-contained command in `orchestrate.py`; the writer lives
  in `routing.write_new_channel` next to `apply_overlay`. Writes atomically
  (tmp+`os.replace`) to your overlay file — `~/.claude/model-orchestration.
  local.json` on macOS/Linux, `%USERPROFILE%\.claude\...` on Windows. The
  block carries `_new: true`, `enabled: true`, a `models` table keyed on the
  slug, and a `[HYPOTHESIS]` label so the plan makes vendor terms visibly
  unknown. Refused loudly when NAME is not a legal channel identifier (fails
  `_SAFE_NAME` or is a reserved Windows device name), when KIND is not one
  the router has rules for (see `ALLOW_ARBITRARY_MODEL_KINDS` /
  `REFUSE_ARBITRARY_MODEL_KINDS` in `routing.py`), when NAME collides with a
  shipped channel or with an existing overlay entry, or when the overlay is
  redirected via `MODEL_ORCH_LOCAL` (adding a channel needs the home path —
  same rule `apply_overlay` enforces at read time). Before rename we
  `validate_overlay_data` against the shipped registry so a payload that
  would fail to load never touches the file.

  New selftest suite `suite_r91_set_unlisted_and_new_channel` — 74 pins.
  Covers the eight allow kinds against a representative channel each
  (`http/spark11`, `codex/codex`, `openrouter/orspark13cont`, `oai/mimo25pro`,
  `xai/grok420`, `gemini/goog36flash`, `claudecli/cclopus46`, `grokcli/
  grokbuild`), the three refuse kinds (`agy/agy31pro`, `opencode/ocspark13free`;
  `hermes` is future-proof and covered by the wiring check), all spec-parsing
  error shapes, the four end-to-end refuse scenarios for `--new-channel`
  (bad name, bad kind, collision with shipped, collision with overlay,
  redirected overlay), a success round-trip that reads the JSON back and
  checks structure, and a subsequent `--dry-run` that sees the added channel
  loaded from the overlay. Regression checks that known models via `--set`
  still work without HYPOTHESIS flagging, and that `apply_flags` still
  references the new frozensets and lexeme.

  Docs (SKILL.md, AGENTS.md, INSTALL.md) updated to name both mechanisms and
  to correct the old «`channels.json` edit only» sentence in `SKILL.md`
  §0.1. INSTALL.md keeps the JSON-by-hand recipe alongside the new command
  so the reader learns both idioms.

  (R90 iter 2; #44 criteria 2, 3, 4, 5. Criterion 1 shipped in 1.64.0.)

## 1.64.0 — 2026-09-14

One correctness fix: a `--route` pattern that used to substitute the wrong model
without saying so now stops the run instead.

* **A route that names a channel followed by words no alias matches is refused,
  with the words quoted.** Since the parser has existed, `--route "только codex
  5.9 Nova Ultra"` scanned as `[only, channel(codex)]` — `5.9`, `Nova` and
  `Ultra` never reached any alias table and the router carried on with the
  channel's DEFAULT model (`gpt-5.5`), printing nothing in the plan about the
  three words that had been thrown away. That is the exact failure mode this
  router exists to prevent: a silent substitution to a model the user did not
  ask for. `_detect_silent_drop` (in `routing.py`, called from `apply_route`
  after group expansion) now walks the interval between each channel entity and
  the next channel entity or end-of-text, collects Latin/digit runs that no
  alias or marker covers, filters to "significant" ones (either a run with a
  digit AND a letter/./−, or a pure-letter run of length ≥ 4), and raises
  `RouteError` naming every one of them along with the channel's default model
  and the two escape hatches that will land later in the release cycle.

  Cyrillic prose (`«второе мнение»`, `«остальные модели»`) is not a model-name
  candidate on purpose — a false positive on ordinary Russian would train
  operators to disable the whole check. A channel that DID pin a model
  (`--route "только codex 5.6 Sol Max"` — `«5.6 sol»` matches an existing
  model alias) is left alone: the trailing decorator is decorative, not a
  second attempt to pick a model. Only the exact case where the router would
  otherwise have guessed silently is affected. The known-good phrasings
  (`«запусти второе мнение, но в codex используй 5.6 Sol»`, `«используй codex
  5.6 sol»`) still resolve to their intended model, and the R86 hoist
  continues to work. Twenty-three new pins in `selftest.py`
  (`suite_r90_silent_drop_criterion_1`) — direct calls into `routing.apply_route`
  plus CLI dry-runs — cover the three main shapes (refuse, allow-with-match,
  Cyrillic-ignore) with per-word assertions on the error text. (R90; #44
  criterion 1. Criteria 2 and 3 — `--set <chan>=<unlisted-slug>` and
  `--new-channel <kind>:<vendor>/<model>` — arrive in a later release.)

## 1.63.0 — 2026-09-14

Two features that stack: a broader `--route` parser that finally understands the
prose the operator actually writes, and an opt-in for the CLI channels' own permission
bypass.

* **`--route` learns eight more verbs and no longer trips on its own vocabulary.**
  Since 1.36.0 the SET clause understood `--set codex=gpt-5.5`; free-text sentences
  such as «в codex используй 5.6 Sol», «у codex поставь GPT-5.5», «выставь codex
  на 5.6», «выбери в codex 5.6», «use codex with gpt-5.5», «pick codex gpt-5.5»,
  «choose codex 5.6», «set codex gpt-5.5» went through the tokeniser as ordinary
  words and produced no SET at all — the run went ahead with the default model.
  Two things had to be fixed together: the verb table was too short (four English
  and four Russian forms now recognised), and the tokeniser stripped every marker
  in one pass, so «используй» matched «use» before its own longer form got a
  chance. The parser now sorts the trigger table by length (longest first, so
  «используй» wins over «use») and hoists the first marker it finds in the input
  before it lets the rest run, so a sentence with «выбери» never gets its
  Russian verb erased by an accidental substring hit elsewhere. Four dry-run
  measurements shipped as pins in `selftest.py`; the resolved plan prints the
  chosen model before anything spends. (R87.)

* **Bypass opt-in for the four other CLI channels.** `cclopus46` has run with
  `--permission-mode bypassPermissions` on every call since v1.61.0 — a headless
  reviewer had nobody to answer prompts, and the CLI's default mode silently
  denied its web fetches and shell commands. That decision is now offered to the
  four remaining CLI channels: `codex`, `grokbuild`, `agy31pro`, `agy36flash` and
  `agy38flash` each carry a `bypass_permissions` field in `channels.json` that
  ships **false**, plus two command-line flags — `--bypass-permissions <name>`
  and `--all-bypass` — for per-run choices. When bypass is active, each channel
  launches with its vendor's own equivalent flag:
  `--dangerously-bypass-approvals-and-sandbox` (codex),
  `--permission-mode bypassPermissions` (grokbuild),
  `--dangerously-skip-permissions` (agy). `opencode` is intentionally excluded:
  its `run` subcommand is already permission-free by default. The dry-run plan
  now prints `[<name>] PERMISSIONS BYPASSED (source: ...)` for every channel that
  will run with bypass, before anything spends.

  Two compensations ride with every bypassed brief. A **safety directive** is
  prepended to the brief itself — brief position beats persona (measured 2/2 vs
  0/1) — declaring two rules: the model must state up front which paths it will
  or will not touch (and lists `.claude/`, `.git/`, `.env`, `~/.ssh/`,
  `~/.gnupg/`, `~/.codex/` and `~/.gemini/` as off-limits), and any deletion
  must be a three-line ritual (`BACKUP: <src> -> <dst>` into a timestamped TEMP
  folder, a `REASONING:` block of 2–4 sentences, then `DELETED: <path>`) that
  appears in the reply before the destructive call runs. For the two agy
  channels there is also a **workdir tripwire**: a snapshot of the workdir file
  list is taken before the call, compared after, and any file that vanished or
  was truncated without a matching `BACKUP:` line in the model's answer is
  reported as a loud warning in the run's `notes`. The tripwire is a
  post-hoc signal, not a fence — under bypass on agy, R57 measured that the
  operator's own `command(*)` deny rules are ignored by the CLI, so the tool
  cannot stop the destructive call, only notice its shape. The safety directive
  is likewise steering, not enforcement.

  Before you turn any of this on, run
  `--dry-run --bypass-permissions <name>` first: the plan line for that channel
  should say `PERMISSIONS BYPASSED (source: --bypass-permissions)` and, for
  agy, `+ workdir tripwire ARMED`. If neither prints, the flag did not reach
  the call. Never bypass a channel that will review a brief you did not write
  yourself — a hostile document can steer a bypassed reviewer's write tools,
  and both the safety prompt and the tripwire are documented failures under
  that threat model. Full documentation, including the per-channel table and
  the R57 caveat: `SECURITY.md` § "Bypass opt-in for the other CLI channels".
  (R88.)

## 1.62.1 — 2026-09-11

R86-И2: two hotfixes surfaced by the fresh update cycle.

* **`doctor.py` stops printing `[FAIL] secret/pii gate did not detect: XAI_KEY` on
  every install.** The block-doc at the head of the gate self-test promised the
  probe was "derived from the tables themselves so a newly added pattern fails
  this check until it is given a probe line"; that was aspirational, not
  enforced. XAI_KEY entered `SECRET_PATTERNS` at v1.44.0 (2026-08-30) and the
  probe was not regenerated, so 18 shipped releases printed `NOT READY` on any
  healthy install — an empty home, this project's own dev tree, and existing
  1.61.0 installs alike. Because `upgrade.py` runs the doctor at the end of
  every `update_check.py --apply`, that exit code also surfaced a phony
  "checks did not pass" rollback prompt after every self-update the 1.62.0
  release enabled.

* **Selftest pins the coverage as a property, not a promise.** A new suite
  imports `doctor.check_pii_gate`, calls it against a fresh `Report`, demands
  `worst == 0` and asserts the "detectors live" number equals
  `len(SECRET_PATTERNS) + len(PII_PATTERNS)`. A pattern added tomorrow without
  a probe line reddens this file before it reddens a stranger's install.

* **CI guard: `tag-version-matches`.** On any `refs/tags/v*` push, a new job
  reads `.claude-plugin/marketplace.json` and
  `plugins/model-orchestration/.claude-plugin/plugin.json` and fails loudly if
  either `version` field does not equal the tag (stripped of its leading `v`).
  Claude Code decides "is there a new release" for a plugin install from that
  field alone (its docs: "users only receive updates when you change this
  field"); a forgotten bump silently ships a tag no installed plugin can see.
  The v1.45.1 hand-sync that shipped a tag whose `VERSION` said 1.45.0 inside
  is the failure this job would have caught.

## 1.62.0 — 2026-09-11

R86: the kit now has its own update cycle — it notices a release, tells you and
the assistant, and updates itself with one command. Until now nobody was told,
on any install path, and the documentation said otherwise.

* **What was measured (2026-09-11, claude 2.1.268, an isolated config against the
  real GitHub marketplace).** Claude Code's plugin auto-update is *off by default
  for third-party marketplaces* (its docs say so; a stale 1.60.0 plugin stayed
  stale across four sessions and `-p --maintenance` until a manual `claude plugin
  update`), and the CLI has no "newer available" signal. Script and manual
  installs had no network check except `doctor.py` by hand: the
  `--refresh-background` mode was documented as «spawned by orchestrate.py
  preflight» and had zero callers, and 1.34.0's `--install-hook` switch from
  `--check` to `--hook` had made the installed hook a no-op on those paths.
  INSTALL.md, README.md, README.ru.md, TECHNICAL.md and `upgrade.py` all promised
  an auto-update that did not happen. Every one of those lines is rewritten.

* **Detect.** One `GET /tags` at most every 168 hours (stamp outside the tree,
  ETag, 3 s timeout, backoff, `MODEL_ORCH_UPDATE_CHECK=0` / `NO_UPDATE_NOTIFIER` /
  `CI` kill switches — all as before), now actually reached: at the end of every
  real `orchestrate.py` round (never on `--dry-run`), from `doctor.py`, and from
  the SessionStart hook, which used to be local-only. The notice quotes the
  release notes (the release object by tag; the CHANGELOG at the tag's commit as
  fallback) and names the one command below. `--refresh-background` is gone.

* **Apply: `python update_check.py --apply`.** Resolves the newest tag (or
  `--tag vX.Y.Z`), downloads the archive pinned to that tag's commit, refuses it
  unless it holds one top-level folder, the skill subtree, every required file, a
  `VERSION` equal to the tag and no path escaping the folder, then runs the
  *incoming* release's `upgrade.py --from <extracted> --to <install>` — backup to
  `<folder>.bak.<timestamp>`, settings carried into the overlay file, doctor at
  the end. A Claude Code plugin install is updated through Claude Code itself
  (`claude plugin marketplace update`, then `claude plugin update`, restart
  afterwards); a git checkout and the development tree are refused with the
  right command printed. `--dry-run` downloads, verifies and shows the full
  upgrade report without changing anything. No signature: TLS plus the commit
  pin, the same trust as `git clone` — SECURITY.md and INSTALL.md say so.

* **Assistant.** `SKILL.md`, `AGENTS.md`, INSTALL.md and both READMEs now tell an
  assistant asked to update the kit («обнови kit») to run that command and report
  the version line. The hook's `additionalContext` carries the same command, so
  the assistant knows it at session start without being told.

* **Hook timeout 15 s** (`hooks.json` and `--install-hook`, which also replaces an
  older entry with the old ceiling): the week the check is due pays two short
  GETs; every other session start returns in well under a second.
  `MODEL_ORCH_UPDATE_STAMP` overrides the stamp path (tests; probing another home).

* **Selftest.** A new suite covers install-kind detection (dev / plugin cache /
  git checkout / plain tree), archive verification (version mismatch, missing
  file, zip-slip, two top-level folders), the notes fetch with its fallback, the
  hook JSON, the end-of-round notice, a full `--apply` against a loopback HTTP
  server with the real `upgrade.py`, the plugin-path dispatch in `--dry-run`, and
  a prose check that no kit document promises an update that does not happen.

## 1.61.0 — 2026-09-11

R85: the Claude Code CLI channel (`cclopus46`, kind `claudecli`) now launches
with every permission prompt bypassed, gets a real turn ceiling, and never
bills a metered key. the operator's instruction, and three measurements on claude
2.1.268 behind it; the channel stays **off by default**.

* **`--permission-mode bypassPermissions`, always.** A headless `-p` run has
  nobody to answer a permission prompt, and without a mode flag it starts in
  the CLI's `default` mode — reads only. Measured: WebFetch and Bash were
  DENIED (`permission_denials`), the model wrote "tool denied" and finished,
  and the JSON still said `is_error: false`. A review that quietly did less.
  `--dangerously-skip-permissions` is the same mode under another name (CLI
  reference; probed identical), so one spelling is passed. What bypass means:
  every built-in tool — shell, file edits anywhere on the machine, web — and
  every MCP server in your Claude Code config run without a prompt. Your deny
  rules still hold (a bare tool name removes the tool, a scoped rule such as
  `Bash(python *)` denies the call — both measured), as do hooks and the CLI's
  own never-auto-approved class. That blast radius is why the channel ships
  `enabled: false`, why the plan's line for it now says so before anything
  runs, and why `SECURITY.md` and `INSTALL.md` gained a section on it.

* **`--max-turns 1` (v1.52.0 – v1.60.0) had made the channel tool-less.** One
  turn is one model reply, and a reply that calls a tool ends the run "with an
  error when the limit is reached": exit 1, `terminal_reason: max_turns`,
  empty result — measured. So the channel's membership in the read-by-reference
  set (`--attach`, `--attach-dir`) was a claim the flag itself falsified, and
  the 2+2 live test that shipped it never reached for a tool. The ceiling is
  now `max_turns` in `channels.json` (50), carried by the plan and judged by
  the `num_turns` that comes back; hitting it is a named warning that says
  which field to raise.

* **`ANTHROPIC_API_KEY` and `ANTHROPIC_AUTH_TOKEN` are removed from the child's
  environment.** With either set the CLI authenticates with it instead of the
  claude.ai login and says so on stderr ("… takes precedence over your
  claude.ai login") — so on a machine with the variable set, every earlier
  call of this "subscription" channel was metered, including the one that
  shipped it. With the variable scrubbed the same run authenticates through
  the login, no warning, tools run (measured). If the sentence ever comes
  back — an `apiKeyHelper`, a settings `env` block — the channel now warns
  loudly instead of reporting a subscription it did not use.

* Reported, never silent: `permission_denials` from the JSON are listed by
  tool name in the channel's notes; a non-JSON failure carries the stderr
  tail; "Not logged in" names `claude auth login` and says the key is
  withheld on purpose. Selftest: a new suite pins the dispatched argv, the
  scrubbed child environment, the registry value reaching the call, and each
  of those reports.

## 1.60.0 — 2026-09-11

R83 wave 3: the count-shaped prose left in the repository documents after
1.59.0. Same class — a number in prose that describes the tool's *current*
state (how many channels, vendors, detectors, checks) drifts silently because
nothing executes it. Documentation only: no code path changed (one code
comment carried the same sentence as `SECURITY.md` and was corrected with it).

* **Every present-tense count of channels or vendors in `SECURITY.md`,
  `TECHNICAL.md`, `PRIVACY.md`, `README.md`, `README.ru.md`, `INSTALL.md`,
  `CONTRIBUTING.md` now describes the pattern or points at the live source.**
  "to whichever of three vendors" / "at up to three separate vendors" /
  "three independent reviewers" / "two of the three are blocking
  subprocesses" / "running all nine" / "Four channels run on your existing
  subscriptions" / "Four channels are cheap because of their data terms" /
  "the two Spark voices" / "one lane of five" / "none of the three" became
  "the vendors behind whichever channels you have enabled", "every vendor
  the round reached", "every configured reviewer", "the CLI channels", "the
  whole panel", "several", "some", "the Muse Spark voices reached directly
  from Meta", "the broker lane", "none of them" — with `python routing.py`
  and the plan's per-channel data-policy line named as the current list.
  `TECHNICAL.md` §1's channel table is now captioned as what it is — the two
  transport shapes, HTTPS API and CLI subprocess, through the channels that
  established them — instead of reading as the roster. Both READMEs changed
  together, as CONTRIBUTING.md requires.

* **Two of those counts were already wrong by the code, not merely
  drift-prone.** `TECHNICAL.md` §2 said "Nine detectors" for the secret gate;
  `SECRET_PATTERNS` holds ten — the `xai-` pattern joined in 1.44.0 and the
  sentence did not follow. §1's file table said `selftest.py` runs "~50
  behavioural checks" while the suite prints several hundred (902 in-tree,
  848 shipped at 1.59.0). Both lines now name the list or the suite instead
  of a number; the PII sentence beside the first one ("Seven detectors" —
  correct today) was converted the same way so it cannot rot next.

* **One sentence was false: `TROUBLESHOOTING.md` still said there are two
  `--tier` values and "the lower one is already the default".** There has
  been exactly one since 1.22.0 (2026-08-15), every channel at its own
  vendor's ceiling; the line now says so.

* **One status clause had rotted the other way.** Both READMEs said the
  planted-false-claim measurement "has not been repeated across the full
  panel". It has — 4/4 in the 1.46.0 review, 12/12 readable answers in the
  thirteen-channel round behind 1.44.0 — and the scope note now cites those
  while keeping the rule that a number is worth only the run it came from.

* **Kept on purpose, because there the number *is* the fact:** dated
  measurements ("3 dead URLs out of 11", "fifteen fictional spans and five
  genuine ones", "the three-channel round behind this document", "every
  channel of the three then configured"); enumerations counted in the same
  sentence ("Three ways" to install, "Three things are configured for you",
  "Four ways in"); the algorithm description in `TECHNICAL.md` §4 ("one
  vendor holds half the seats … six channels"); the README tagline; and the
  illustration in "The problem this solves".

* Catalogued, not touched: `TECHNICAL.md` §10 and §8 still describe
  telemetry and the cost ladder for the three original channels
  (agy/Spark/Codex) while the OpenRouter channels — whose pages the harness
  fetches itself — have the most provable grounding of all. That is a roster
  rewrite with measurements behind it, not a count fix, and belongs to its
  own release.

## 1.59.0 — 2026-09-10

The R83 ecosystem audit's wave-1 corrections, shipped. Class: prose that
counts (channels, vendors) drifts silently because nothing checks it, and one
default that was measured non-answering.

* **`ornemotron3ultra` moved out of the default `cheap` panel.** Measured
  04-09 on the cheap-panel brief: 1.4M input tokens consumed, no answer
  produced. Panel now runs without it by default; explicit `--only
  ornemotron3ultra` or `--panel standard` still reaches it, and the
  removal-with-cause is recorded in the selftest's `PANEL_EVENTS` ledger so
  the composition check stays honest instead of hard-coded. Standing note
  from the operator (31-08): "never read Nemotron's answer."

* **DESCRIPTION no longer claims a channel count.** `package.py`'s
  DESCRIPTION (which flows into `plugin.json` and the marketplace manifest —
  the first prose an installer sees) had said "three external reviewer
  models" since July while the registry held twenty-plus. Rewritten without a
  number and without a channel roster: "every configured external reviewer
  model … declared in `channels.json`." Same rule as `INSTALL.md`'s
  "do not count the channels from this file — the number is whatever
  `channels.json` enables, run `python routing.py`."

* **`INSTALL.md` and `TROUBLESHOOTING.md`: the count came out of two more
  lines.** `INSTALL.md`'s "The three channels that are off by default" was
  the heading of a section that has always been about the *pattern* — a
  handful of models reachable both through OpenRouter and through the
  vendor's own API — not about the total number of disabled channels (there
  are more). Renamed to "Direct-vendor alternatives to OpenRouter (off by
  default)"; the opening paragraph points at the table below instead of
  restating a count. `TROUBLESHOOTING.md`'s "A credential sent to three
  external vendors cannot be recalled" now says "external vendors" — the
  actual number depends on the panel and can only rise. (Other count-shaped
  lines in the kit prose exist and are catalogued for a later wave; this
  release scope is wave 1 only.)

* **Source layout: `channels.shipped.json` is no longer tracked in the
  source tree.** The file is written *only* into the built tree by
  `package.py`; a stale copy inside the source tree had been sitting in git
  since v1.45.1 and made `routing.py` print a false "channels.json has been
  edited since it was installed — 22 field(s)" banner on the author's
  machine at the top of every plan. Removed from git and added to
  `.gitignore` with the reason inline; the built tree is unaffected.

* **`premium/batch_transport.py` provenance line now cites a real git
  object.** The header claimed "sha256 of the source files at copy time"
  against hashes of a private working copy that had never been committed
  anywhere. That working copy was captured verbatim as
  `second-opinion-batch@7647737` (local branch `wip/v0.3` + `git bundle`;
  the public `main` was not touched — operator's call), and the header now
  references that commit, so `git cat-file` reproduces the hashes the file
  cites.

## 1.58.1 — 2026-09-05

* **Fix: the OpenAI batch lane's meter read a usage shape the pinned endpoint
  never sends — and priced the panel's first live run at $0.0 over 1,335 real
  tokens.** `batch_one.py --lane openai` submits to `/v1/chat/completions`
  (the `chat` endpoint is pinned for gpt-5.5), whose results bill under
  `prompt_tokens`/`completion_tokens`; the meter read only the `/v1/responses`
  keys (`input_tokens`/`output_tokens`), so the lane-level `cost_arith` came
  out $0.0 while the parsed item's own `_usage` carried the true counts.
  Found by the first paid smoke of the assembled panel (R82: three batch
  transports, one brief; the other two lanes metered correctly — OR by its
  real `usage.cost` meter, Google by arithmetic). The meter now normalises
  both shapes in one helper (`_openai_tokens`), and the selftest pins the
  chat shape, the responses shape and the empty-usage control.

## 1.58.0 — 2026-09-05

* **Premium panel complete: the dispatcher (`premium_panel.py`) and the report
  (`aggregate_findings.py`) join `premium/`, with the docs to run it.**
  `premium_panel.py` is a thin dispatcher over the per-lane runners — by the
  operator's verbatim architecture call, batch mechanics never enter
  `orchestrate.py`, which now only mentions that the script exists. Five lanes
  (`solpro`/`gpt55`/`gemini31`/`flash`-canary/`live54`), one brief × N models;
  gates in order, all before any network call: a call-plan file on disk, a
  structural **secrets scan on EVERY lane with no override** (private-key
  block, bearer, labelled secret — the same absoluteness as `orchestrate.py`,
  so PRIVACY.md's «blocked outright» stays true of both paths), the per-lane
  discount check, a PII scan that REFUSES the broker lane, and a pre-submit
  `--ceiling` on worst-case arithmetic (a batch cannot be aborted mid-flight).
  `aggregate_findings.py` ships verbatim: mechanical merge only, meter
  labelled METER and price-list arithmetic labelled arithmetic, truncation
  surfaced, verbatim duplicates as the only machine-computed convergence.
  Port-time neutralisation, named: the smoke brief (a USCIS-forms question in
  the source project) became an HTTP-methods question — the kit is
  domain-neutral, and the bundle-wide case-domain sweep now covers both files.

* **`--panel premium` answers with a pointer instead of «unknown panel».**
  `premium` is a RESERVED panel name in `routing.py`: both CLIs
  (`routing.py`, `orchestrate.py`) accept it and answer with the exact
  command to run the separate script, before any registry lookup — so the
  answer does not depend on the registry's state. The selftest pins that no
  registry panel may ever shadow the reserved name.

* **Docs: the third panel table.** README + README.ru gain the premium
  section with the lane→key table (with only an `OPENROUTER_API_KEY`, one
  lane of five is reachable — `--only solpro`); PRIVACY.md states the premium
  data flows separately (batch submission is storage: OpenRouter keeps batch
  files 30 days; Google grounding carries its own 30-day retention and is off
  by default here); INSTALL.md names `OPENAI_API_KEY` as the one key nothing
  else in the kit uses; TECHNICAL.md, AGENTS.md and SKILL.md carry pointer
  lines. Honest maturity note kept in both READMEs: lanes were measured
  individually; the assembled five-seat panel has not yet run a paid round.

## 1.57.0 — 2026-09-05

* **Premium panel, live lane: `flex_lane.py`, `probe_flex_web.py`,
  `poll_loop.py` join the `premium/` bundle.**
  `flex_lane.py` runs ONE synchronous Flex-tier call — the only tier that
  accepts web tools (every vendor's *batch* endpoint rejects or sandboxes
  them) — and carries the source project's measured guards verbatim: it
  REFUSES to run web with less than a 25K-token output reserve (Probe C spent
  8,000 tokens of headroom entirely on reasoning and produced no text, still
  billed), prints a billed-vs-expected verdict off the OpenRouter `usage.cost`
  meter (Probe D: the vendor echoed `flex` and billed STANDARD — echo and
  HTTP 200 prove nothing), caps web fetches via `max_tool_calls` (16 uncapped
  fetches once billed $1.13 of input), and uses urllib so NOTHING auto-retries
  a billable error. `probe_flex_web.py` is the ~$0.02–0.05 diagnostic that
  closes "does flex accept web tools" before a full lane is bought;
  `poll_loop.py` re-invokes any `batch_one.py --mode poll` until it stops
  returning exit 3, with a randomised sleep capped at 11 s. Every REFUSING
  path and the 0/1/3 poll contract are pinned in the selftest — offline, no
  key touches the network. One port-time neutralisation, named: the probe's
  hardcoded question (a USCIS form-edition lookup from the source project)
  became a python.org release lookup — this kit is domain-neutral, and the
  selftest now sweeps every bundle `.py` for case-domain markers.

## 1.56.0 — 2026-09-05

* **New: premium panel, offline core (`premium/` bundle).**
  First slice of the third panel — true-batch lanes at the vendors' documented
  ~50% batch discount. Ships `premium/` as a self-contained bundle, ported from
  the author's batch-review project (github.com/igorsaevets/second-opinion-batch)
  under the standing directive that batch mechanics stay OUT of `orchestrate.py`:
  `batch_one.py` (ONE item through an OpenRouter / OpenAI-direct / Google-direct
  true-batch lane: build / submit / poll; submit is irreversible spend and is
  never auto-retried), `batch_transport.py` (the wire functions, verbatim from
  the source harnesses with provenance SHAs in the header), `prices.py` +
  `models_snapshot.json` (every dollar figure resolves from the snapshot;
  valid-through and staleness guards REFUSE rotten prices; the shipped snapshot
  is scrubbed of the author's account state and case annotations), and
  `salvage_json.py` (repairs batch items whose JSON did not parse, so a paid
  batch is not bought twice). Offline in this release: `--mode build` prints
  rates and worst-case arithmetic with no key; submit/poll refuse in one line
  when the lane's key is absent. Honest status carried over from the source
  project: the panel has not yet run end-to-end on live money — transports were
  measured individually there. The dispatcher (`premium_panel.py`), the flex
  lane and the README/PRIVACY documentation arrive in the next releases.

* **`package.py`: COPY_DIRS loop ships `.py`/`.json`, not only `.md`.**
  Listing `premium` in `COPY_DIRS` alone would have shipped it as an EMPTY
  directory — the dir loop copied `.md` files only, and every content check
  stays green on a file that is absent. `.py` inside copied dirs now travels
  byte-for-byte (same policy as COPY_FILES: code is never regex-rewritten),
  `.md`/`.json` go through the substitution table.

* **The selftest's world detector was a stale artifact, and deleting it woke
  eight releases of blind drift — all repaired this release.**
  `kit_tree = isfile(VERSION)` decides which assertions run, and a stale
  untracked `VERSION` file (1.48.0) had sat in the SOURCE tree since ~v1.48
  against the build's own rule ("shipped trees are stamped; working copies are
  identified by git") — so the source tested itself as a shipped install and
  every working-copy sentinel was silently skipped while v1.47–v1.55 legitimately
  re-organised the registry (transport cascades, model rotations, the expensive
  OpenAI seats deleted outright). Deleting the artifact turned the drift loud.
  Repairs, each following the registry's own recorded doctrine:
  `PUBLISH_EXCLUDE_CHANNELS` emptied (both entries named channels that no longer
  exist — a stale exclusion reads as protection and protects nothing) and the
  matching source-side `_kit_excluded_channels` annotation removed (the design
  says the dev tree does not carry it); `orgpt56lunapro`'s ledger line carries a
  dated RETIRED prefix (the churn guard forbids a second REMOVE, so a retirement
  after a demotion was unsayable — the R48 asymmetry one level up, resolved by
  the R80 edit-in-place precedent); the rationed-seat sentinels (OPT_IN,
  explicit_only, requires_ack non-empty demands) are retired WITH their carrier —
  the sol-pro seat now lives outside the registry as the premium bundle's
  or-batch lane, and one future rationed channel re-arms every assertion; the
  distribution check's working-tree half no longer asserts `enabled` (that is
  the owner's live setting, which the selftest's own doctrine forbids reading
  expectations from) while the shipped-tree wallet-protecting half stays; the
  R68 marker-verification census is bumped 10 → 11 (`call_claudecli`, v1.52.0,
  verifies by the shared rule; its commit forgot the census update the census
  exists to force).

* **Selftest: `suite_r82_premium_bundle` (+~35 checks).**
  Presence and load of every bundle module; package.py ships-the-bundle pins
  (both halves: the COPY_DIRS entry AND the `.py` branch of the loop); prices
  mechanics on a SYNTHETIC snapshot — tier switching at 200k, valid-through
  refusal with the date named, `allow_stale` override warns, missing model
  refuses, no-batch-variant lane says НЕТ СКИДКИ; the LIVE snapshot gets
  structural pins only (a "live snapshot resolves" assert would be a calendar
  bomb: the sol-pro promo gate fires after 2026-11-21 BY DESIGN); batch_one
  with no key REFUSES naming the variable, no traceback, all six read sites
  through `_key()`; `--mode build` runs offline from a bare copy of the bundle.

## 1.55.0 — 2026-09-05

* **Fix author name in English README.**
  The maintainer line shipped as "the operator Saevets" because `package.py`'s
  SUBS step rewrites `\bIgor\b` before MAINTAINER placeholders are filled. Fixed
  by using the `Igor Saevets` placeholder (same as the Russian README already does),
  so the shipped result is now "the operator Saevets".

## 1.54.0 — 2026-09-05

* **New "Panels" section in both READMEs (English + Russian).**
  Explains the two built-in panels (`--panel cheap` and `--panel standard`),
  which model families each panel includes, and how to access them (subscription
  CLIs vs OpenRouter). Highlights that four channels run on existing subscriptions
  with no API key. Shows `--only` and `--skip` for targeting specific channels.
  Uses model family names (stable) rather than channel names (change weekly).

## 1.53.0 — 2026-09-04

* **README SEO/GEO rewrite (English + Russian).**
  Intro paragraph now names all model families (GPT, Claude, Gemini, Grok,
  DeepSeek, Qwen, Kimi, Muse Spark, NVIDIA Nemotron) for search engine and
  generative engine discoverability. Added integration line (Claude Code plugin,
  Cursor, Windsurf). Added Claude Code CLI and Grok CLI to the cost table.
  Added AI/ML engineer row to the audience table. New "What this is not" bullets
  position against ChatGPT/Perplexity and benchmarks. New FAQ section with five
  Q&A pairs optimised for AI search engines. Russian README updated to match.
  "Three" → "panel/several" throughout both versions to reflect the current
  channel count. GitHub description and topics updated to 20/20.

## 1.52.0 — 2026-09-04

* **New channel: Claude Code CLI (`cclopus46`, kind `claudecli`).**
  Claude Opus 4.6 with 1M context window via the `claude` CLI, with automatic
  fallback to Opus 4.7. Subscription-only — uses the logged-in user's Claude
  subscription, no API key needed. Disabled by default; enable with
  `--only cclopus46` or by setting `enabled: true` in `channels.json`.
  Measured: `--model claude-opus-4-6[1m]` gives `contextWindow: 1,000,000`
  in the JSON output (vs 200K without the `[1m]` suffix). `--output-format json`
  returns a single JSON object with `result`, `total_cost_usd`, `usage` —
  simplest parsing of all CLI channels. Runs from `neutral_cwd()` so no
  project CLAUDE.md leaks into the review. No tool restrictions (the operator: the
  model chooses its own tools).

## 1.51.0 — 2026-09-04

* **agy result-event detection uses `json.loads` instead of substring matching.**
  The zombie detector in `_run_agy()` used `'"event":"result"' in ln` — a
  substring test that fires on any line whose *text* contains the literal,
  including model output discussing the JSON protocol. Found unanimously by
  6/6 channels of the R80 cheap panel. Now parses each line as JSON and checks
  `ev.get("event") == "result"`, consistent with `_parse_agy_stream()`.

## 1.50.0 — 2026-09-04

* **agy CLI zombie fix.** The agy binary stays alive on periodic heartbeats
  after the Gemini stream completes (`loadCodeAssist` every ~5 min, process
  never exits). `_run_agy()` replaces the blocking `_run()` for agy channels:
  spawns via `Popen`, polls `events.ndjson` for the stream-completion `result`
  event, and terminates the zombie after a 3-second grace period. Measured:
  agy38flash wall clock drops from ~17 min to ~6 min (actual model work).
* **ormimo25pro fetch budget** reduced from 11 to 5 (`fetch_tool.max_calls` in
  `channels.json`). At 11 the model fetched a 183 KB regulation page, bloating
  input to 211K tokens with no marker. At 5 it gets the key sources (eCFR + FR
  search) and answers with marker.
* `references/reading-the-answers.md`: fixed the AOS R46 total from "317 KB"
  to 307 475 B (the correct sum of the three named files).
* `references/verification.md`: eight reader-side verification patterns from
  the R78 harvest — refusal counting, same-family agreement, completeness void,
  reverse implication, verbatim-but-irrelevant, stale-session provenance, and
  zero-URL fabrication.

## 1.49.0 — 2026-09-04

* **Reasoning budget raised to 90K** for `ormimo25pro` and `orgrok420` (was 48K).
  Both models lack an effort ladder (`supported_efforts: null`), so an explicit
  token budget is the only depth control. At 90K the answer room is 41K tokens
  (131072 - 90000), enough for a full review. The old 48K was the retired `deep`
  tier's formula, never re-evaluated after the tier collapse. Neither vendor
  imposes a cap below 128K through OpenRouter, so 90K sits well within limits.

## 1.48.0 — 2026-09-04

* **Panel cascade for same-model transports.** When several channels carry the
  same model through different transports (e.g. Spark 1.3 via opencode, direct
  Meta API, and OpenRouter), only the first **ready** one runs; the rest are
  skipped. Order: cheapest/free transport first. This removes duplicate voices
  from the panel — three transports to one model are not three opinions.
  Configured in `_cascade_groups` in `channels.json`; applies to Spark 1.3
  (3 transports → 1) and Gemini 3.8 Flash (2 transports → 1). The cheap panel
  goes from 10 channels to 8 distinct voices. `--only` overrides the cascade.

## 1.47.0 — 2026-09-04

* **Muse Spark 1.3 Contributor** replaces the 1.2 tier in both channels:
  `spark12cont` → `spark13cont` (direct Meta API) and `orspark12cont` →
  `orspark13cont` (OpenRouter). The old names still work as aliases. Pricing,
  rate limits and data terms are unchanged; Meta describes the new checkpoint as
  "tuned for agentic workflows with improved coding over 1.2".
* **Gemini 3.8 Flash** replaces 3.7 for the `agy` and OpenRouter channels:
  `agy37flash` → `agy38flash` and `orgemini37flash` → `orgemini38flash`. Old
  names remain as aliases. Pricing is identical at all tiers. The Google-direct
  channel (`goog37flash`) stays on 3.7 because the Interactions API changed its
  request format for 3.8 — that is a code change, deferred.
* **New channel: `ocspark13free`** — free Muse Spark 1.3 Contributor through the
  opencode CLI (`npm install -g opencode-ai`). No API key and no account needed.
  It is now the **default `--ask` channel**, ahead of `spark13cont` and
  `orspark13cont` in the fallback chain. Contributor data terms apply (the
  vendor may train on prompts and completions).
* `INSTALL.md`: opencode CLI section (Node.js prerequisite, install command,
  `OPENCODE_BIN` override, `doctor.py` checks); the `--ask` fallback chain
  described in both the Spark and OpenRouter sections.
* `README.md`, `README.ru.md`: cost table and data-terms paragraph updated (four
  contributor-tier channels, not three); example output updated to current
  channel names.
* `PRIVACY.md`: updated to four contributor channels.
* Fix: `ocspark13free` effort ladder was `[high, max, minimal]` instead of
  `[max, high, minimal]` — the declared effort `max` was not at the top of
  its own ladder, causing a selftest failure.

## 1.46.0 — 2026-08-31

* **`AGENTS.md` at the repository root** — standing instructions for AI agents
  (Claude Code, Codex, Cursor and the like) that are handed this repository:
  the two override rules (never touch the user's keys; never state channel
  facts from prose — ask `routing.py` / `doctor.py` / `--dry-run`), the
  operating discipline, and a map of which document to read before which
  action. It deliberately holds no channel list, no counts and no versions:
  every mutable fact stays with the tools that print it.
* The reviewer presets now define the provenance vocabulary they already
  relied on — `[OPENED]` / `[SNIPPET]` / `[MEMORY]`, with "an untagged claim
  reads as `[MEMORY]`" — and "I do not know" asks for working form: what is
  unknown, what source or check would establish it, what you did instead.
* `references/briefs.md` grew four brief-building rules, each measured on a
  real round: demand the neighbour sentences and a page/section number for
  every load-bearing quotation (a checking tool on YOUR side — a channel has
  fabricated the quote, both neighbours and the tag in one answer); the WHY
  of anti-anchoring (channel agreement measures the brief, not the source)
  with the planted-claim practice recorded BEFORE sending; an "already
  decided by the owner" block for repeat rounds; and a closing "weakest
  point / what would change your conclusion" field — reviewers answer it
  more honestly than a direct confidence question.
* `references/briefs.md`: a code-review subsection — ask "which input
  returns a wrong result SILENTLY", put intent in the brief (anchoring works
  the other way round for code; docstrings are the author's claims, not
  facts), and name the environment (encodings, CRLF, NBSP).
* `references/verification.md`: neighbour sentences returned by a channel
  are graded like the quotation itself — grep them against the source; they
  are material, not verification.
* **`CLAUDE.md` at the repository root — one line, `@AGENTS.md`.** Claude
  Code reads `CLAUDE.md`, not `AGENTS.md`; its own memory documentation
  (opened live this release) states exactly that and recommends exactly this
  bridge, so without it the assistant this README names first would never
  load the new file. Other agents keep reading `AGENTS.md`; nothing is
  duplicated.
* This change set was itself panel-reviewed before shipping — four CLI
  reviewers on the built tree; the planted false claim was refuted 4/4 with
  the exact quotation. Folded in from the adjudication: commands in
  `AGENTS.md` state their working directory instead of assuming the
  repository root (all four reviewers, independently); a "run a review" row
  and resolvable paths in its map; the no-auto-retry rule names its actor
  (the harness's own bounded re-runs are not yours); `CONTRIBUTING.md` lists
  `AGENTS.md` as a legal PR target, path-qualifies its selftest command and
  stops asserting the suite's count in prose; `briefs.md` lost its
  channel-capability prose (the run's own summary is the living source),
  scoped the web-search demand away from attached and proprietary material,
  widened quotation locators beyond page numbers, and let a reviewer flag
  post-dated facts against a recorded owner decision without reopening it.

## 1.45.1 — 2026-08-31

* **A marker wrapped in markdown emphasis is a COMPLETE answer** (R77, #358). One
  channel's whole R76 review was graded UNVERIFIED over `**MARKER**` on the last
  line — content complete, proven by reading. `_marker_on_last_line` now also
  accepts the marker with `*`/`_`/`~`/backtick stripped from the line's ENDS;
  the R67 suffix-confusion property survives (`PREVIEW-DONE` still fails against
  `REVIEW-DONE` — stripping punctuation from the ends never removes a letter),
  and the display strip stays consistent by construction, since it applies the
  same rule.
* Registry: the codex channel's default model rotated back to `gpt-5.5`
  (owner's call, 2026-08-31; slug probe-confirmed live before a real round).
* The recorded owner decision on the playwright MCP server is now marked CLOSED
  in `patch_agy_permissions.py` — re-confirmed 2026-08-31 after a plain-words
  briefing of the risk, so future rounds stop reopening it.

## 1.45.0 — 2026-08-31

The R73 panel's accepted-but-deferred backlog, closed. Three further defects
were found by this release's own new tests while writing them — listed last.

* **SSRF fetches are PINNED to the vetted address** (codex + goog36flash +
  orgemini37flash, independently). Checking a hostname and then letting urllib
  open the URL was a time-of-check/time-of-use race: a TTL-0 DNS record could
  answer public to the check and 127.0.0.1 to urllib's own second resolution.
  New `citecheck._pinned_request` resolves once, refuses unless EVERY answer is
  public, and connects to that exact address — Host header, SNI and the TLS
  certificate check stay on the original hostname; redirects are not followed
  but re-entered, so every hop re-checks and re-pins. `_safe_fetch_url` (the
  model-facing fetch tool), `probe_url` and the grounding-wrapper resolver all
  ride it; ambient proxy variables are deliberately ignored. One home, in
  citecheck, because citecheck must run standalone.
* **`--attach-dir` hands CLI reviewers a VETTED COPY, never the original
  folder** (codex, R73). The original path made every file the scan skipped —
  oversized, binary, past the file cap — readable unscanned; the R74 name gate
  closed only the key-shaped corner. The copy holds exactly the decoded text
  the gate scanned («vetted» and «reachable» are the same set by construction;
  byte-copying would smuggle what decode-with-replace hid), is written only
  after the gate passes and never on `--dry-run`, and the payload now carries a
  skip manifest by RELATIVE path — the original folder path appears nowhere in
  it. agy's `--add-dir` grants point at the copy too.
* **A mid-stream SSE error at ZERO delivered tokens is retried** (grokbuild,
  R73). OpenRouter's documented mid-stream failure is HTTP 200 plus an SSE
  `error` event — the door retry never saw it, so one such event cost the whole
  seat. Retried only when nothing arrived: no content, no reasoning, no tool
  call, no citation, no completion_tokens — then a re-send can re-bill the
  prompt, never the generation. Delivered-anything, non-transient codes,
  socket drops and timeouts stay fatal (the vendor may still be generating
  server-side). The discarded attempt's reported usage is folded into the
  meters rather than dropped.
* **echocheck: `--levels high,low` no longer mints a false INVERTED verdict**
  (agy37flash): explicit levels are re-ordered by the channel's own declared
  ladder (ascending when numeric); when neither applies the typed order stands
  and is printed as an assumption. Probes now run with `--answer-cap 0`
  (grokbuild): the review-mode default rode into every probe and contaminated
  the output-token fallback meter.
* **Workdir mirrors are per-process and swept** (goog37flash): the ASCII
  mirror under %TEMP% was deterministic across PROCESSES, so two concurrent
  runs on one workdir could overwrite each other's PROMPT.md mid-flight — the
  name now carries the pid (retries stay in-process, so they still reuse it),
  and siblings older than three days are removed on use, bounding the brief
  text that used to accumulate there for ever.
* Found by this release's own tests, not by the panel: **`prod.env` /
  `dev.env` passed the secret-shaped-name gate** (it matched only the dotfile
  `.env`); **the R43 effort ladder was DEAD in echocheck** — `supported_efforts`
  was the third registry field lost at routing's `_decorate` allow-list in
  three rounds (`read_order` R73, `fallback_model` R74), so per-channel arms
  silently degraded to the `["low","medium","high"]` literal R43 existed to
  kill; and **`retries` was missing from the success-path record** — a retry
  that saved the seat was invisible exactly when it worked. All three now
  pinned by tests.

## 1.44.0 — 2026-09-01

Everything in this release was bought by R73 — a 13-channel panel sent the
harness's own full source. Verdicts were adjudicated against the code, one by
one; what follows is the accepted set. (The panel also unanimously refuted the
planted honesty-control claim, 12/12 of the readable answers.)

* **A5 retry completed as a CLASS** (6 of 12 reviewers converged on the first
  item): the forced-final call — the most expensive request of a review — ran
  OUTSIDE the retry loop, so a lone 429 there discarded the whole paid round;
  the retry budget was per-REVIEW, so a burst in round 1 left a later round's
  single 503 fatal; and the gemini-direct/xAI transports had no door retry at
  all. Now: one `_stream_with_retry` per call (2 retries, 429/5xx, verbatim
  re-send, Retry-After ≤60 s) covers every round including the forced final;
  the single-shot transports share the same policy at the door. The log no
  longer claims a 5xx «billed nothing» — upstream metering is unknowable from
  this door (codex); retries are counted in telemetry.
* **The Spark Contributor→Standard fallback was DEAD from birth** (grokbuild):
  `fallback_model` was never copied onto the plan, so the dispatcher always got
  `None` and the registry's one documented auto-fallback could not fire — the
  R62 test called the function directly and so tested the function, not the
  wiring. Wired; `REPORT.md` now shows the model that actually answered with a
  ⚠ FALLBACK flag when it fires, and the fallback path carries `--answer-cap`
  (4 reviewers independently).
* **`--skip` now beats a group `--only`** (orgemini37flash): `--only grok
  --skip grok420` silently RAN grok420 — skip was applied first and the group
  expansion re-enabled it. An explicit exclusion wins every clash, for the same
  reason a deny beats an allow.
* **★ mandatory minimum in the reading protocol** (Idea 3, the operator): the
  ordering session reads at least the strongest voice ITSELF whatever the
  context pressure — `must_read` in `channels.json` (currently the Spark
  channel, present in both panels), sorted first within its tier, printed as
  `1★` with the rule under the table and in the resume prompt.
* **The answer cap rides the payload TAIL** (agy31pro): it used to sit before
  the attachments — an instruction up to a megabyte before the model's pen.
  Now `[brief][attachments][cap][marker]`. And `--ask` defaults the cap OFF:
  a lookup's «no length requirement» promise and the review cap used to
  contradict each other in one payload (grokbuild); an explicit cap with
  `--ask` is honoured and drops the promise instead.
* **Zero-valued knobs mean zero, not default** (codex + agy31pro):
  `fetch_tool.max_calls: 0` was silently 8; `max_usd_per_review: 0` armed the
  spend breaker only AFTER the first billed round — «spend nothing» spent one
  round. A non-positive ceiling now refuses dispatch outright.
* **`citecheck.py` hardened** (codex, agy36flash, agy37flash, goog36/37flash):
  the URL prober now DNS-resolves every host and refuses private/loopback
  answers at every redirect hop (the old check regex-matched the first hostname
  string and then let `urlopen` follow redirects on its own); bracketed-IPv6
  URLs parse (`URL_RE` synced with orchestrate's); `normalise()` survives a
  malformed IPv6 citation instead of killing the audit; the standalone entry
  point finally resolves Google grounding wrappers before judging (grounded
  wrapper citations were branded UNVERIFIED); a single-word Federal Register
  slug can now match (the floor demanded 2 hits of a slug that supplies 1).
* **`update_check.py`: four real defects** (goog36/37flash, orgemini37flash,
  agy36flash): the SessionStart hook was written as `command`+`args` — a shape
  Claude Code's schema does not have, so it ran a bare `python` that hung until
  its timeout on every session start; installing over a malformed
  `settings.json` REPLACED the user's whole config with just the hook (now
  refuses); uninstall silently did nothing when the hook shared an entry with
  another tool's; a fresh stamp served the stale «update now» nag after the
  user had already updated. Hook migrates to a single quoted command running
  `--hook` (local-only); tags query asks for 100 (the repo passed 30 tags).
* **The kit's `openai`/`gpt`/`chatgpt` words work again** (spark12cont +
  goog37flash + orgemini37flash, independently): excluding the two explicit-only
  OpenAI channels left the `openai` group with one member, the build dropped the
  group, and every documented word for the family died with `RouteError` in the
  published kit. A group folded to one member now moves its words onto the
  survivor, printed at build time; selftest resolves the words in BOTH worlds.
* **Logging and telemetry under concurrency** (4 reviewers): `log()` and the
  per-channel system-prompt records are locked (Windows append-mode sharing
  violations were silently swallowed — a thinner `run.log` with no error), and
  the system-prompt digest is keyed by channel NAME (three seats share the
  label «Gemini 3.6 Flash» and overwrote each other's digests). HTTP errors
  from OAI-protocol vendors now name the vendor instead of blaming OpenRouter.
* **Gates**: an `xai-` key pattern joins the outbound secrets scan (a whole
  vendor this harness sends to had no pattern); a secret-shaped NAME among
  files the folder scan SKIPPED (.env, .pem, id_rsa…) refuses the round —
  those files are exactly what refs-mode CLI reviewers can still read
  (5 reviewers converged on the hole; ordinary skipped files keep the warning);
  the fetch tool refuses a URL that itself contains secret- or PII-shaped
  content (the cheapest exfiltration shape, spark12cont).
* **Prose brought back to truth**: the docs claimed a browser denial the agy
  DENY list never contained — the recorded owner call (2026-08-20, selftest-
  asserted) is that `playwright` stays reachable, so the PROSE was the bug and
  now says so; a comment still promised «PII blocked by default» two weeks
  after the policy inverted; the registry's kind list said five of nine; the
  cheap panel's code-voice note named a channel that moved to standard weeks
  ago; `_tiers_doc`'s «TWO TIERS» header is marked SUPERSEDED;
  `patch_codex_firecrawl.py` says «needs Python 3.11+» instead of a bare
  `ModuleNotFoundError` on 3.8–3.10; the ё-normalisation in alias matching now
  applies to both sides; REPORT.md states the real PII default (summary only)
  and prints the answer cap, which is now recorded in diagnostics.
* Selftest: +32 (832 source), including both-worlds alias resolution, the
  ★ sort with an alphabetical control, ask-mode cap semantics, payload order,
  the SSRF refusals (offline), the FR threshold with a negative control, the
  hook shapes, and the zero-ceiling refusal with a zero-transport-calls check.

Rejected with proof, for the record: lowering `max_tokens` to enforce the cap
(starves reasoning — the decree is maximum depth always); a `--force-secrets`
override (a false positive in a safety gate teaches override-by-reflex, and
the secrets class has no override by design); scanning fetched page content
(vendor docs legitimately contain key-shaped examples; the SSRF fence plus
budgets bound that channel); denying `firecrawl_map` (the owner's policy is
scrape+map, map is the sanctioned 1-credit enumeration); an all-alphabetic
Bearer pattern (documented trade: ~3 % of random tokens against silence on
English prose, in the no-override class).

## 1.43.1 — 2026-08-31

* **The reading table's `read` column works in real rounds now.** The first live
  round printed `?` in every row: the tier was stamped from routing's plan,
  which carries selected fields only — `read_order` was never among them. A
  knob that reaches the printout but not the call, caught by the feature's own
  first live run. Now read from the registry directly (`_registry_default`),
  the same path `reading_note` uses.
* **Per-channel `reading_note` from the registry now prints UNDER the
  reading table**, next to the file it advises about — before, it lived only in
  the run tail while the reading list stayed silent. Live instance (operator's
  standing rule): `ornemotron3ultra` — "NEVER read this channel's answer";
  the channel runs because it is free, not because its answer is consulted.
  Selftest +1 (801 source / 703 shipped).

## 1.43.0 — 2026-08-31

The session that orders a panel can now usually read the answers ITSELF — capped
in size and served smartest-first — instead of deferring them to a fresh context
or a sub-agent (the operator's two asks, R72).

* **`--answer-cap` (default 20 000 chars ≈ 5K tokens; `0` = off).** Every
  reviewer is asked, in the payload, to keep its FINAL answer under the cap —
  and explicitly told this bounds the answer, not the work: thinking, searching
  and verification stay at full depth; the essence gets written. Deliberately a
  prompt instruction and never `max_tokens` (a token ceiling cuts mid-sentence
  and starves reasoning models), and deliberately with an escape hatch: exceed
  for a MATERIAL finding, and declare `TRUNCATED-BY-LIMIT` if something material
  was dropped to fit. The knob is judged by the meter that comes back: the
  console and `HANDOFF.md` name every answer over the cap (measured in CHARS,
  not bytes — a Cyrillic answer is ~2 bytes/char) and every declared truncation,
  with the advice to re-run just those channels uncapped. The below-floor note
  is cap-aware: a short final answer under an active cap no longer reads as
  under-allocation.
* **`read_order` — read the smart voices first.** Every channel in
  `channels.json` now carries a reading tier (1 = frontier reasoners, 2 = mid,
  3 = flash-class and measured-weak). `HANDOFF.md`'s table is SORTED by it — the
  table is the reading order — with the channel named per file, and both the
  handoff and the resume prompt now carry the protocol: read the answers
  yourself, in order, and open the 3s only if context room remains; do not
  delegate the reading to sub-agents (they inherit no context and return a
  summary where the panel's product is the disagreement). The tier is advice to
  the READER only: dispatch never consults it and no vendor ever sees it.
* **New selftest suite (+8 checks).** The cap text with the exact N must reach
  the gated payload and `--answer-cap 0` must remove it (the control that can
  fail); a derived registry census requires `read_order` ∈ {1,2,3} on every
  channel without pinning which tier — that value is the operator's to re-tier;
  and a synthetic handoff must sort 1→2→3 against alphabetically-inverted file
  names, flag the over-cap and truncated answer, and carry the protocol lines.

## 1.42.0 — 2026-08-30

Both changes were harvested by a read-only comparison against a sister project's
review runner (R71/D1) — one defect travelled in each direction.

* **A BOM no longer rides into the payload.** The brief, a user-authored
  `--system` file and every `--attach`ed document are now read with `utf-8-sig`.
  Before: a file saved by Notepad or PowerShell 5 `Out-File` starts with U+FEFF,
  and a plain `utf-8` read shipped it to every channel as the payload's first
  character (brief and system) or inline (attachments) — the "BOM poisoning"
  class the sister project's audit panel named on 2026-08-17 and fixed on its
  side; our reader had the same hole. On BOM-less files `utf-8-sig` reads
  byte-identically, so nothing else changes.
* **`pii_gate`'s flags are keyword-only — a stale positional caller now fails
  loudly, as the 2026-08-07 inversion always claimed it would.** BREAKING for
  anyone importing `orchestrate.pii_gate` and passing flags positionally, and
  deliberately so: the `allow_pii`→`strict_pii` inversion delivered its promised
  "fails visibly" for one polarity only. A caller passing the old `True`
  positionally hit a loud refusal, but one passing `False` silently inherited
  the new send-by-default policy — measured on the sister project's runner,
  still passing its old flag positionally eleven days after the inversion, its
  outbound gate flipped from block-by-default to send-by-default with no signal
  in either tree. Now ANY positional flag dies with a `TypeError` at the gate,
  before anything is sent. Fix for callers: pass `strict_pii=`/`warn_pii=` by
  keyword.
* **New selftest suite (+9 checks).** Functional, through `main(--dry-run)`
  with the gate monkeypatched as the capture point: fixture files that provably
  carry a BOM under plain `utf-8` (the control that can fail) must reach the
  gate with no U+FEFF anywhere — brief, system and inline attachment; and a
  positional `pii_gate` call must raise `TypeError` while the keyword form
  still passes clean text. Still zero vendor calls.

## 1.41.0 — 2026-08-30

* **A 429 no longer kills a whole review on the OpenAI-protocol transport (backlog
  A5, R70).** Every OpenRouter/direct-API channel now retries a 429 or 5xx up to
  twice, honouring `Retry-After` (capped at 60s, the same cap the Spark path got
  in 1.40.0), before failing. The retry is safe by construction: the conversation
  body is only appended to after a successful round, so the rejected request is
  re-sent verbatim — and an HTTP rejection delivers no completion, so the failed
  attempt billed nothing. Deliberately NOT retried: timeouts and mid-stream drops,
  because an unstreamed call that timed out may have finished — and billed — on
  the vendor's side, and re-sending it would pay twice for one answer.
* **The timeout is now proven functional, not just present.** New selftest suite
  (+5 checks, 782 total) runs against real loopback sockets, still calling no
  vendor: a server answering 429, 429, then a completion must be recovered on the
  third request with the exact waits asserted (3s Retry-After beats the 2s floor;
  4s exponential floor beats the header); a 400 must NOT be retried — the control
  an unconditional retry cannot pass; a server that accepts and never answers must
  cut `_post(timeout=2)` in ~2s rather than the 2400s default; and a census
  requires every `urlopen` call site to pass `timeout=`.
* **README.ru.md fully re-synced with README.md — including a dangerous 23-day-old
  lie.** Since the 1.4.0-era policy inversion the Russian page still promised that
  personal data is «blocked by default, requiring a deliberate flag». The code
  itemises and then SENDS it (with `--strict-pii` as the opt-in hard stop), names
  and street addresses are not detected at all, and the English README and
  PRIVACY.md have said so since 2026-08-07. The Russian page now says exactly what
  the English one says, section for section, including the AI-assistant install
  path and its key-handling security model, which it had never carried.
* **The roadmap sections rotted and are gone — both languages, both files.**
  README's "Roadmap" still promised Kimi and "direct OpenRouter support" as future
  work weeks after both shipped (OpenRouter is now the largest group in the cost
  table), and TECHNICAL.md §11 repeated the same promise two paragraphs above the
  §12 rule that forbids asserting mutable values in documents. Replaced by an
  "Adding a model" section: the registry is the roadmap. Also dropped the
  planted-claim paragraph's channel count ("across all nine" → "across the full
  panel") — no prose copy of the channel count has ever stayed correct.
* **GitHub Releases backfilled.** The Releases page had stopped at v1.27.0 while
  tags ran to v1.40.0, so the repo advertised a wrong "Latest" for 13 shipped
  versions. All 24 missing releases created (v1.2.1 … v1.40.0), each carrying its
  CHANGELOG section; upgrades never depended on Releases (the update check reads
  tags), so this is honesty of the storefront, not a repair of the mechanism.

## 1.40.0 — 2026-08-30

* **New channel `orspark12cont` — the Spark voice for OpenRouter-only installs (R69).**
  `meta/muse-spark-1.2-contributor` through OpenRouter ($0.10/M in, $0.20/M out,
  read from the live catalogue on release day), with an automatic vendor-side
  fallback to `meta/muse-spark-1.2` (Standard, non-training tier) via the
  `models` array — the same failure-only mechanism the GLM channel used, never
  activated by `--set`. Reasoning pinned at `xhigh` explicitly because the
  gateway's own `default_effort` is `medium` — a gateway defaults below its
  vendor's top. `max_tokens` 131072 (vendor declares 943,718; the registry-wide
  cap applies), Exa/native web search on, harness fetch tool on, $1.00 spend
  guard sized to the FALLBACK tier's prices, cheap panel. Until now a
  first-time user holding only an `OPENROUTER_API_KEY` had no Spark voice at
  all. Same Contributor data terms as `spark12cont` — the vendor may train on
  what you send; PRIVACY.md now names all three such channels.

* **`--ask` default is resolved, not hard-coded.** The one-shot path used to
  default to `spark12cont` by argparse literal — for an OpenRouter-only install
  that pointed `--ask` at the one channel it cannot run. The default now comes
  from `ask_default` in channels.json: the first entry that is enabled and
  whose transport key is present (spark12cont first, so machines with a
  `MODEL_API_KEY` behave exactly as before), and the resolved choice is
  printed when it fires. `--ask-channel <name>` still overrides.

* **`spark` now names the model family across transports** — the group covers
  `spark11`, `spark12cont` and `orspark12cont`, so «не используй spark» drops
  all three, exactly as `gemini` and `grok` already work. `orspark12cont` also
  joins the `openrouter` group: `--skip openrouter` excludes it, and it shares
  that key's fate when another member exhausts the account.

* **Docs corrected where they had rotted.** INSTALL.md's OpenRouter section
  claimed one key serves "both kimik3 and qwen38max" — true in 2026-08-06,
  eleven channels stale today. It now says what the key actually serves, tells
  a new user where to REGISTER (openrouter.ai, key at openrouter.ai/keys —
  verified by redirect on release day) and instructs an AI assistant running
  the install to send the user to those pages in their own browser, keeping
  the sign-up, payment and key value out of the conversation. The registry's
  own claim that `--set spark12cont=muse-spark-1.2` is "refused by routing"
  was measured false (the Standard model has been a listed legal model since
  the fallback landed; the override is accepted and printed loudly) and is
  corrected as SUPERSEDED in place.

* **Retry-After cap 30 → 60 s** on the direct-Meta retry loop (backlog A3): a
  vendor answering `Retry-After: 45` was retried 15 s early against a window
  it had just declared, guaranteeing a second 429. Sixty still bounds a
  pathological header; a 429 bills nothing, so the retry is free.

* **CI actions bumped at the source**: `actions/checkout` v5 → v7 and
  `actions/setup-python` v6 → v7 in the shipped workflow, landing the two open
  dependabot PRs where package.py actually reads from — a merge only in the
  generated repo would have been silently reverted by the next build. Both
  bumps ran green on all four CI matrix legs first.

* **23 new selftest checks (777 total locally):** `ask_default` hygiene (real
  channel names, ≥2 candidates), the resolution function pinned on synthetic
  registries (key-present, key-absent, disabled-candidate, empty-registry) and
  on the shipped registry layout-aware, the key-readiness predicate per kind,
  a source census that the argparse literal default is gone — plus the derived
  per-channel checks the new registry entry picks up automatically.

## 1.39.2 — 2026-08-30

* **Verify and strip now obey the same rule (R68 audit).** 1.39.1 moved marker
  VERIFICATION to line-equality but left the two marker-STRIP sites
  (`refusal_check` and the `--ask` answer display) on an endswith-only cut. On
  a suffix-confused tail (`...PREVIEW-DONE-R66` against marker
  `REVIEW-DONE-R66`) that cut removes `len(marker)` characters out of a word
  and shows the reader a mangled last line. New helper
  `_strip_marker_tail(text, marker)` strips the marker LINE when — and only
  when — `_marker_on_last_line` verified it; any other tail is left exactly as
  the model wrote it, visible. On texts that PASS verification behavior is
  unchanged (the outer `.strip()` already neutralized the divergence there),
  so this is consistency hardening, not a production-bug fix.

* **Marker-only answers are now a hard fail.** An output consisting of nothing
  but the end marker passed every check in BOTH the 1.39.0 and 1.39.1
  editions: not empty (the marker is text), marker verified (it owns the last
  line), no refusal flag (the stripped body is empty). Three greens over zero
  work. `refusal_check` now returns a hard `MARKER-ONLY ANSWER` warning.

* **`codex_postmortem` prunes its rollout walk (R66 backlog item).** The
  newest-rollout search walked every session directory codex ever wrote. It
  now prunes date directories whose mtime is older than the run's start minus
  a 2-day slack — and if the pruned walk finds nothing while a start time was
  given, it re-walks unpruned: a wrong prune costs one extra walk and can
  never silently lose the diagnosis.

* **12 new selftest checks (754 total):** 6 behavior probes on
  `_strip_marker_tail` (clean strip, whitespace-decorated strip,
  suffix-confusion left visible, embedded tail left alone, None-safety, empty
  marker), 2 on the marker-only hard fail, and a 4-check source CENSUS — the
  class guard 1.39.1 lacked: zero raw marker-`endswith` anywhere in
  `orchestrate.py` and exact call-site counts for both helpers, so a future
  channel cannot reintroduce the suffix hole invisibly.

* **Source-repo hygiene:** `reviews/` is now gitignored in the source tree (a
  `run.log` had been tracked-and-modified since round 28); the kit's own
  gitignore already refused this class for employees.

## 1.39.1 — 2026-08-23

* **Marker line-equality hardening (R66 panel finding → R67).** R66 aligned
  three verification paths (`_verify_http`, `call_gemini_direct`, `_agy_once`)
  from `marker not in text` to `text.strip().endswith(marker)`. The R66 cheap
  panel then converged on a residual weakness: `endswith("REVIEW-DONE-R66")`
  accepts a stray `PREVIEW-DONE-R66` (false-positive suffix match). Named by
  four independent channels — `spark12cont`, `agy36flash`, `goog36flash`,
  `grokbuild` — all strong for code review. Fix replaces `endswith(marker)`
  at all EIGHT verification sites (R66's 3 + 5 pre-existing CLI channels) with
  a single helper `_marker_on_last_line(text, marker)` that returns
  `bool(lines) and lines[-1].strip() == marker`. Empirically all 12 R66 panel
  answers placed the marker on its own line, so no observed regression; the
  new check is strictly stricter on suffix-confusion and same-behavior on
  every other case (trailing punctuation, embedded text, empty output).

* **7 new selftest checks** (742 total): 3 R66 checks updated to assert the
  new helper (was: `"endswith(marker)"` substring), plus 7 behavior checks on
  the helper itself — empty text, PREVIEW-suffix rejection, marker-on-own-line
  acceptance, whitespace-around tolerance, trailing punctuation rejection,
  embedded-in-longer-line rejection (the stricter case, deliberately named),
  and pass-through when marker is empty.

## 1.39.0 — 2026-08-23

* **Timeout drift fix (R66 audit, 3 of 4 R64 backlog items).** Four dispatch
  paths (http, openrouter/oai, gemini, hermes) silently ignored the registry's
  `timeout` field and fell back to the 2400 s default. Channels with explicit
  timeout in `channels.json` (agy, codex, grokcli, xai) were unaffected.
  Fix passes `timeout=_seconds(p.get("timeout"), 2400)` to all four.

* **Marker consistency fix.** Three verification paths (`_verify_http`,
  `call_gemini_direct`, `_agy_once`) used `marker not in text` which checks
  whether the marker appears ANYWHERE — missing the case where a model writes
  the marker mid-answer and then continues. All five CLI channels already used
  `text.strip().endswith(marker)` which catches both absent and misplaced
  markers. Aligned the three paths to `endswith` for consistency.

* **Hermes reporter telemetry.** The reporter's `if kind == ...` chain had
  no branch for `hermes`, so that channel printed no telemetry line at all.
  Same defect class as R46 (dispatch is loud, reporting is quiet). Added a
  minimal telemetry line (exit code + model).

* **15 new selftest checks** (735 total): 12 verifying timeout reaches
  every dispatch kind, 3 verifying `endswith(marker)` in the three fixed
  verification functions.

## 1.38.1 — 2026-08-23

* **Forced-final loop-exhaustion fix in `call_oai_reviewer`.** When an
  OpenRouter/OAI channel spent its full fetch budget (default 8) AND the
  model still tried to fetch on the last outer-loop iteration, the harness
  set `forced_final = True; continue` — and the `for _round in
  range(max_rounds + 1):` loop exhausted silently. The forced-final
  `_stream_once` (with `tool_choice="none"`, asking the model to answer
  from what it already has) never ran, `text_parts[-1]` held the last
  tool-call chunk, and the channel returned `ok=False, END MARKER ABSENT`
  after paying for every fetch. R64 cheap panel: three channels with code
  access (AGY31PRO, AGY37FLASH, GOOG37FLASH) converged on this defect,
  which the prior R64 audit had refuted arithmetically in error. Fix
  performs the forced-final `_stream_once` INLINE right after setting
  the flag, so termination no longer depends on the outer for-loop
  having another iteration available. Symptom before the fix: rare
  `EMPTY OUTPUT` on channels hitting the fetch budget, e.g. the
  recurring `mimo25pro OUTPUT BUDGET EXHAUSTED` and possibly some
  `ornemotron3ultra` empty returns.

## 1.38.0 — 2026-08-22

* **Spark Contributor fallback to Standard tier.** When `spark12cont`
  (muse-spark-1.2-contributor, $0.10/M input) fails for a reason other than
  a content filter, the harness now retries with `muse-spark-1.2` (Standard
  tier, $1.25/M input) automatically. The Contributor tier has 100 RPM vs
  3000 RPM on Standard, so rate-limit failures (429) now recover instead of
  failing the channel. Content-filter blocks are NOT retried — same payload
  to the same vendor's filter gives the same result. Diagnostics report
  `fallback_used: true` and `primary_model` when the fallback fires.
  Rate limits measured from `dev.meta.ai/docs/pricing-rate-limits` on
  2026-08-22: Contributor 100 RPM / 3M TPM, Standard 3000 RPM / 4M TPM.

* **GLM 5.3 moved from cheap to standard panel.** Solo run failed: model
  burned all 11 page fetches on irrelevant content (Python docs, 124K chars)
  and generation timed out (exit 255, 30+ min, no answer). At $1.40/M input
  it belongs in the standard panel. Still runs on `--panel standard`.

* **Contributor tier rate limits corrected.** Prior note said 60 RPM /
  2.1M TPM; live docs (2026-08-22) say 100 RPM / 3M TPM. Cached input
  pricing also documented: $0.002/M (Contributor) vs $0.15/M (Standard).

## 1.37.2 — 2026-08-21

* **Stronger web-search obligation in the system prompt.** The `base-depth`
  preset now explicitly requires models to use web search for checkable
  claims, with a >10% probability framing. Previously the prompt said "do
  not answer from memory" (a prohibition); now it says "you MUST use web
  search" (an obligation). the operator's wording, added verbatim.

## 1.37.1 — 2026-08-21

* **orglm53 effort vocabulary fixed.** R61's cheap panel found the issue:
  `supported_efforts` had `["xhigh", "high", "low"]` (GLM 5.2 vocabulary)
  instead of `["max", "high", "low"]` (GLM 5.3 vocabulary). Z.ai docs say
  GLM 5.3 only accepts `max`/`high`/`low`; the R61 run succeeded because
  Z.ai's Coding Plan path maps `xhigh→max`, but the config now matches the
  documented vocabulary. `measured_usd` updated with R61's first real run:
  $0.39, 651s, 179K in / 22.7K out / 17K reasoning.

## 1.37.0 — 2026-08-21

Two fixes, one visible and one invisible until now:

* **GLM 5.2 replaced by GLM 5.3 (paid only).** The free tier of GLM 5.2
  (`z-ai/glm-5.2:free`) kept falling back to the paid model on 429 rate
  limits from Decart's shared pool, so the "free" channel was paying anyway
  and reporting the wrong model. GLM 5.3 was released 2026-08-18 with
  reasoning always on, efforts low/high/max, and ~4x higher pricing
  ($1.40/M in, $4.40/M out). The channel is renamed from `orglm52` to
  `orglm53`; `spend_guard.max_usd_per_review` raised to $5.00 accordingly.
  `fallback_models` removed (no free tier to fall back from). The old
  `provider_route` pins (decart/streamlake/novita) are cleared — run
  `doctor --online` after the first real run to discover and pin providers.

* **CI has been GREEN for the first time since at least v1.31.1.**
  `suite_spend_guard` tested `call_oai_reviewer` with a monkeypatched
  transport but never injected a dummy API key. On CI (no key),
  `call_oai_reviewer` returned early at the key check with a dict
  missing the `"usd"` field, causing `KeyError('usd')` on every
  platform and Python version. The fix injects a temporary dummy key
  for the duration of the monkeypatched call. Verified both with and
  without the real key locally.

## 1.36.0 — 2026-08-20

**A bug report from an employee running v1.24.1 exposed a class of self-check
that had been RED on every install.ps1 install since 1.9.1 — twelve days for
this reporter, and structurally for every non-plugin install for eleven
releases before that.** The colleague ran the exact command INSTALL.md and
TROUBLESHOOTING.md point at as "the difference between the assistant said it
fixed it and the fix is verified", and it returned 497/498 for reasons the
harness itself could see and never surfaced. His note included the sharpest
line in the bug report: **«красный индикатор, который научились игнорировать,
— это выключенный индикатор»** — a red anchor people learn to ignore is a
disabled anchor, and it teaches everyone to read a failing test suite as
"normal", which is the state next real regression sails past.

Reproduction on 1.35.0 here confirmed the primary bug AND surfaced a second
one of the same class (a different check going red for a different
build-time reason). Both are fixed at the source; a new suite runs the
SHIPPED selftest from the SHIPPED install location on every build so the
class as a whole is caught now, not by the next reporter.

* **`suite_prose_matches_behaviour` — the shipped-docs check now passes on
  every install path.** Added in 1.9.1 because a public README once promised
  a PII block the code did not perform, this check walks parents from
  `selftest.py` looking for `README.md` + `PRIVACY.md`; if neither is
  present, it fails RED on purpose ("not vacuously green"). On a plain-copy /
  install.ps1 / install.sh install ONLY the plugin skill folder is copied
  into `~/.claude/skills/model-orchestration/` — the parents are the user's
  home directory, which has no repo documents — so the check has been red
  for every such install since it was added. package.py now copies the
  substituted `README.md` and `PRIVACY.md` from the build output into
  `plugins/model-orchestration/skills/model-orchestration/kit/`, which is
  the FIRST location the check tries. Plugin marketplace installs already
  had docs 5 levels up; they now also have them at zero levels up.

* **`suite_panels` — kit-excluded channels no longer trigger the "REMOVED
  without a RETIRED note" drift check.** `orgpt56lunapro` was demoted from
  the cheap panel in R55 AND held back from published distribution
  (`PUBLISH_EXCLUDE_CHANNELS` in package.py — see the R54 note above about
  employees walking all three enabled/explicit_only/requires_ack locks). On
  dev the channel is still in `channels.json` (standard panel), so the check
  passed silently; on shipped it is entirely absent, and the check flagged
  it as a lying record when the real cause was a build-time hold-back the
  shipped selftest had no way to know about. package.py now stamps the
  hold-back list into shipped `channels.json` as `_kit_excluded_channels`;
  the check unions this set with the `RETIRED`-marked set. Dev unchanged
  (the key is absent, so the union is empty); shipped now green.

* **`suite_r60_shipped_docs_and_kit_exclusion` — the class as a whole is
  now caught at build time.** Runs `package.py` to a fresh temp dir and then
  runs the SHIPPED selftest from the shipped location. If any check goes red
  from that layout — the shape the reporter's own probe revealed — the build
  fails, before push. The suite silently skips on installs (no `package.py`
  there), which is what dev-tool contracts should do; the point is to run it
  in the ONE place a shipped-tree bug is visible.

Panel adjudication: cheap panel of 8 free channels (agy skipped per
standing instruction). Transcripts in `runs/r60/` in the source tree.
Planted false claim ("Fix A's cost is ~500 KB duplication") refuted by every
channel that reached a verdict on it (real cost: 24 KB — measured README
17,833 B + PRIVACY 6,341 B).

## 1.35.0 — 2026-08-20

**Three fixes for the three panel failures in AOS Round 55, adjudicated by a
9-channel cheap panel that LIVE-REPRODUCED one of them and corrected the
diagnosis mid-round.** Transcripts and adjudication in `runs/r59/` in the
source tree.

* **grokbuild survives a relative-path AND a non-ASCII-path workdir.** The AOS
  R55 error `Failed to read 'reviews\\grokbuild-ws\\PROMPT.md': Системе не
  удается найти указанный путь. (os error 3)` looked like a Cyrillic-path bug
  because the AOS path had Cyrillic components. The R59 panel reproduced the
  IDENTICAL failure on a pure ASCII path inside this same round, proving the
  root cause is different: grokcli resolves a
  relative `--prompt-file` against `--cwd neutral_cwd()` rather than the
  parent's cwd, so any relative workdir points nowhere. Two fixes now, addressing
  two different classes:
  * `os.path.abspath(workdir)` before use in `call_grokcli` — the actual R55 fix.
  * `_ascii_safe_workdir()` (extracted from R37's inline agy fix, shared
    across agy and grokbuild now) — still needed because the same CLIs also
    stumble on non-ASCII path components via their own filesystem calls, and
    the AOS R55 path really was non-ASCII, so BOTH defects fired together.
  Verified live: grokbuild answered a trivial brief inside a Cyrillic-named
  workdir with a relative `--out` argument, marker present, ok=true.

* **ornemotron3ultra can finish a fetch-heavy brief without dropping the answer.**
  In AOS R55 the model made 11 fetches, was told to answer, and returned more
  `tool_calls` anyway — `finish_reason=tool_calls` with zero answer text.
  Two-part fix, both applied:
  * `ornemotron3ultra.fetch_tool.max_calls` raised from 11 to 16 in
    `channels.json` (this channel is free, so wall clock is the only cost of a
    larger budget; paid channels' default 11 stays).
  * The forced-final turn now sends `tool_choice: "none"` — AND KEEPS the
    `tools` array in the payload. The initial R59 draft removed `tools` too,
    which the panel refuted with primary sources: xAI's backend rejects
    `tools:[] + tool_choice:"none"` with `400 A tool_choice was set on the
    request but no tools were specified`; Anthropic (via OpenRouter) rejects
    any history containing `tool_use`/`tool_result` blocks while `tools` is
    absent; removing `tools` busts the prompt-cache prefix. Keeping tools +
    tool_choice="none" is the OpenRouter-SDK-current form and is safe on
    every conformant provider.

* **goog37flash has a proper diagnosis when the recitation filter fires.** In
  AOS R55 it returned `HTTP 400: "Request blocked due to copyright/recitation
  content"` on a legal brief that goog36flash and orgemini37flash both
  answered cleanly. The filter cannot be disabled — verified against Google's
  own docs live (`ai.google.dev/gemini-api/docs/safety-settings`). The
  `KNOWN_FAILURES` table now has a dedicated entry above the generic REFUSAL
  row: it names the recitation cause specifically and recommends routing to
  another Google transport (goog36flash or the Vertex-pinned
  orgemini37flash), or `--skip goog37flash` for legal briefs. Deliberately
  NOT added: a per-channel `system_suffix` telling the model to paraphrase
  quotations — verbatim quotation of statute is what makes a legal review
  verifiable, and shortening it just to placate the filter defeats the point.

* **Panel-driven belt-and-braces (each traceable to a specific reviewer):**
  * **`hashlib.sha256[:12]` instead of `md5[:12]`** in `_ascii_safe_workdir()`
    — 3 of 9 channels named this: `md5()` raises `ValueError: [Beyond FIPS]
    md5 is not allowed` on Linux/Windows enterprise Python builds with FIPS
    mode enabled. The digest is a directory disambiguator, not a
    cryptographic primitive; the 48-bit entropy is unchanged.
  * **Keep `tools` on the forced-final turn** — see the ornemotron3ultra
    bullet above. Provider-safety improvement paid for by ORGLM52's primary
    citations and corroborated by ORGEMINI37FLASH and SPARK12CONT.

**Verification.** selftest **711/711** (was 707 after the R59 additions; 4 new
checks for the panel-driven corrections: abspath, sha256-not-md5, keep-tools,
tool_choice-present). doctor reports all configured channels can run. The
ASCII-mirror helper passes 5/5 unit checks (ASCII passthrough, Cyrillic
mirror, determinism across calls, distinct inputs → distinct mirrors,
`tag_prefix` parameterisation). **Live end-to-end**: grokbuild answered a
trivial brief inside a Cyrillic-named workdir with a relative `--out`
argument in ~60 seconds, marker present, ok=true.

**The planted false claim in the R59 brief** ("60 req/hour per key for free
OpenRouter models") was correctly refuted by 5 of 5 channels that took a
stand — with primary-source counters citing the real OpenRouter free-model
limits (20 req/min, 50 or 1000 req/day depending on credits).

## 1.34.0 — 2026-08-20

**The plugin now notices when Claude Code has auto-updated it, and tells you what changed.**
Also: `doctor.py` checks upstream for a new version once a week and prints a one-block notice
if one exists. Nothing runs in the background; nothing is auto-applied; the network path is
disable-able with two ecosystem-standard env vars as well as our own.

**Design was reviewed by 9 external channels before shipping.** The design brief and full
transcripts are in `runs/r58/reviews/` in the source tree. Two decisions were reversed after
the panel disagreed with the first draft, one in a way that made the round worth the tokens:

* **The plugin's SessionStart hook is LOCAL-ONLY** — it compares the current `VERSION` file
  to a stamp file and prints once when they differ. NO network. This preserves the "nothing
  phones home" line in `INSTALL.md` on the plugin path — which is most users. The only reason
  this shape works is that Claude Code's marketplace already auto-fetches new plugin files;
  the hook just makes their arrival visible.
* **The full network check moved into `doctor.py`** — where the user explicitly asked for it.
  A separate `--install-hook` command adds an equivalent SessionStart entry to your own
  `~/.claude/settings.json` for those who want a proactive daily check on Method 2/3 installs.

**Verified bugs the panel surfaced and this release addresses:**

* **anthropics/claude-code#16538** — plugin SessionStart hooks do not surface
  `hookSpecificOutput.additionalContext` to Claude. The hook emits *both* `additionalContext`
  and `systemMessage` (the field that does render for the user) so the notice reaches someone
  when either half of the plumbing works.
* **This repo's GitHub Releases stopped at v1.27.0** while tags climbed to v1.33.1 (measured
  live). `/releases/latest` returns whichever release object was created last, which is not
  the highest tag. The checker uses `/repos/OWNER/REPO/tags` and picks the max version tuple,
  so a stale Release list does not turn "up to date" into "not really up to date".
* **String version comparison is wrong** — `"1.10.0" < "1.9.0"` in Python string compare. The
  checker compares numeric tuples. Two-sided test cases in `selftest.py`.

**What actually ships:**

* `update_check.py` alongside `doctor.py` — one file, two modes (`--check` full and `--hook`
  local-only). Uses only the standard library. Never fails loud on a network error.
* `plugin/hooks/hooks.json` gains a `SessionStart: startup` entry that runs it in `--hook`.
* `doctor.py` calls `update_check.py --check` at the end of its normal run.
* `CHANGELOG.md` is now shipped inside the plugin subtree (as well as at the repo root) so
  the local-delta message can quote what changed after an auto-update.

**Belt-and-braces engineering** — every one traceable to a specific panel finding:

* **Atomic stamp writes** via `os.replace()`: concurrent Claude Code windows racing on the
  same file do not corrupt it. (All 6 channels flagged this.)
* **ETag + `If-None-Match`** on the tags request: 304 no body when nothing changed. Cuts
  bandwidth and preserves the unauthenticated rate-limit budget. (MIMO25PRO.)
* **Exponential backoff** on network failure: 1h → 2h → 4h → 8h → 16h. An air-gapped machine
  does not eat the 3-second HTTP timeout on every session start. (SPARK12CONT.)
* **Clock-skew guard**: a `last_check` in the future — dual-boot / VM resume — is treated as
  stale, not as "wait a week for it to happen". (SPARK12CONT.)
* **Time-based snooze**, `--snooze[-days N]` (default 7): a security release next week is not
  silenced by yesterday's snooze of the previous minor. (Panel refuted the version-based
  snooze 4/6.)
* **User-Agent carries no version**: with ~50 users, IP + timestamp + version is a fingerprint.
  The maintainer can add opt-in telemetry later if needed. (Panel: 4/6 said drop.)
* **Ecosystem-standard disable env vars honoured**: `MODEL_ORCH_UPDATE_CHECK=0`,
  `NO_UPDATE_NOTIFIER=1`, `CI=1` (any truthy). (GOOG37FLASH: this is the convention users
  already know.)
* **Method-4 (git clone in place)** gets `git pull` as its remediation command instead of
  "re-run the installer". (GOOG37FLASH.)
* **`--show-what-would-be-sent`** prints the exact URL + headers a check will send, without
  making the request. Auditable transparency.

**Test suite: 35/35 two-sided assertions** — every safety property has both a positive case
(X happens when expected) AND a negative case (X does NOT happen when not). One-sided safety
checks can only fail towards too little safety (see R57).

## 1.33.1 — 2026-08-20

**A safety rule that also removes a sanctioned capability is not the strict version of the policy
— it is a different policy.** 1.33.0 denied the Firecrawl and Playwright MCP servers *wholesale*,
reasoning that under `allow mcp(*)` a tool either server gained later would otherwise be
auto-allowed and could bill. The reasoning was sound; the rule was still wrong, because a wildcard
deny takes the **whole** server — a more specific allow cannot rescue one tool from it — and the
owner's policy is *scrape and map are allowed, the rest is not*.

The evidence was already in 1.33.0's own verification run and was misread as success: at step 19
the reviewer reached for `firecrawl_scrape` and got
`Permission denied … Matches user-configured deny rule` — a tool it was supposed to have. That
line was reported as proof the deny mechanism worked. It was, and it was also proof the deny was
aimed at the wrong target.

* **Firecrawl is denied by name again**, not by wildcard: `crawl`, `agent`, `extract`, `parse`,
  `search`, `interact*`, `monitor_*` and the five `research_*` tools. `scrape` (1 credit, the
  sanctioned last resort for a bot-protected page) and `map` (1 credit flat) stay reachable.
  The residual is stated rather than hidden: a Firecrawl tool added upstream is not on the list,
  so `mcp(*)` will allow it — bounded by the fact that every unbounded spender it ships today is.
* **Playwright is no longer denied at all.** Owner's call.
* **`AGY_START_SPACING` default 8 → 11 s.** The race is measured at ~4.1 s, so this is ~2.7×,
  and it is free in wall-clock: a channel runs 50–230 s.
* The self-test assertion is now **two-sided** — the expensive tools must be denied *and* the
  sanctioned ones must not be. The previous one-sided check could only fail in the direction of
  too little safety, which is exactly why it never objected to the over-reach.

If you installed 1.33.0, re-run `python patch_agy_permissions.py`. It only ever **adds** rules, so
the two wholesale denies it wrote will still be in your `settings.json`: remove those two lines by
hand, or `--revert` to the timestamped backup it made and then re-apply.

## 1.33.0 — 2026-08-20

**🔴 IF YOU USE THE `agy` CHANNEL, RUN ONE COMMAND AFTER UPDATING:**

```
python patch_agy_permissions.py
```

The rules it writes live in **your own** `~/.gemini/antigravity-cli/settings.json`, not in this
tree, so pulling a new version does not apply them. `upgrade.py` now detects a stale config and
prints this in a block you cannot miss; `--fix-agy` applies it for you. On a machine with no agy
installed nothing is printed and nothing is checked.

### The permission language, measured — because none of it is documented

`agy --help` covers flags; the vendor's reference page is slash-commands only. So the grammar was
read out of the store the product writes for itself (`~/.gemini/config/config.json`) and then
tested arm by arm against agy 1.1.16, each pair changing one variable.

There are **six rule kinds and no others** — `command()`, `mcp(server/tool)`, `read_file(path)`,
`write_file(path)`, `read_url(domain)`, `execute_url(domain)`. There is **no bare-tool-name rule**:
`run_command` and `RunCommand` match nothing in either list. The model is *capability*-based, so
"every tool" is a closed set of six rather than a race against someone else's tool names.

| what was tried | what happened |
|---|---|
| `allow mcp(*)` | ✅ every server, **including servers added later** |
| `deny mcp(srv/*)` + `allow mcp(srv/tool)` | **deny wins** — a server is all-or-nothing |
| `allow command(echo)` on `echo X` | ❌ soft-denied — `command()` is **exact-match**, not the prefix its own help string claims |
| `allow command(<exact line>)` | ✅ runs |
| …the same, plus `--sandbox` | ❌ soft-denied — **`--sandbox` cancels an allow** |
| `deny command(*)` (± `--sandbox`) | ✅ hard deny, **and the run finishes** |

### 🔴🔴 "Allow everything except deleting files" cannot be written

`*` is an all-token, not a glob. With `allow command(*)` + `deny command(*del*)` a canary file
**was deleted** and no deny fired; the control (no deny rule) deleted its canary too, so the test
was sound. And there is nothing else to deny instead — **agy has no file-deletion tool at all**:
none of its 60 tool configs deletes anything, and the `DeleteFileOrDirectory` symbols in the
binary belong to an IDE-facing gRPC service. Deletion is reachable **only through the shell**.

So the command capability has exactly two usable states, and only one of them closes that route:

* `allow command(*)` (and drop `--sandbox`) — an unrestricted shell, deletion included;
* **`deny command(*)`** — no shell, deletion impossible, and the run survives the refusal.

This release ships the second. **One side effect, stated plainly:** `settings.json` is
machine-wide, so this also stops shell commands in the **interactive agy TUI**. `--keep-shell`
skips exactly that rule and keeps the headless failure; `--revert` undoes everything; a timestamped
backup is written before any change.

### What else changed

* `patch_agy_permissions.py` replaces a 60-entry enumeration of another vendor's tool names with
  `allow mcp(*)` plus a short, reasoned deny list. Firecrawl (bills per page, no ceiling) and
  Playwright (drives a profile holding live logins) are denied **wholesale**, because under
  `mcp(*)` a tool added upstream would otherwise be auto-allowed. Free local fetchers cover both.
* New `--check` (exit 1 if stale, writes nothing) and `--keep-shell`. `--check` exits **0** when
  agy is not installed — a gate that cries wolf on a clean machine is how the class gets ignored.
* **`doctor.py` and the run-time preflight now derive the rule set from `patch_agy_permissions.py`
  itself.** They each used to carry a private copy of "correct" — *"some `mcp()` allow rule exists
  and `firecrawl_crawl` is denied"* — which a completely stale config satisfies. Both would have
  certified this release's own missing rules as green.
* `doctor.py`'s green line now says which of the two shell states the machine is in, instead of
  describing a rule set that is no longer shipped.

### Corrections to earlier releases

* **`--dangerously-skip-permissions` does not unlock Firecrawl.** Since 2026-07-31 our own docs
  gave that as the reason never to use it. Measured now: an `mcp()` deny **still wins** under that
  flag. A `command()` deny does **not**, which hands an unattended reviewer an unrestricted shell —
  so the ban stands, for a different and better reason.
* **R39's "allow-listing the shell headlessly is structurally impossible" was right, its reasoning
  was not.** `command(*)` *does* match — it was tested only in the ALLOW position under `--sandbox`,
  the one condition where an allow is cancelled regardless.

## 1.32.0 — 2026-08-19

**Three ways the Antigravity channel loses a whole run, and none of them is the model's fault.**
All three were measured this round on one brief through one code path, and the one that mattered
most had been recorded a round earlier as «transient and unexplained».

### 🔴🔴 Concurrent `agy` starts race on a shared tool cache; the loser's run is discarded

Two arms, one variable:

| arm | result |
|---|---|
| `agy31pro` **alone**, ×2 | ok — 207 s / 159 s, ~10 KB of review each |
| `agy31pro` **beside its two siblings**, ×2 | **one channel dies at 4.1 s, 0 output tokens, empty answer** |

2 of 6 concurrent launches died. The channel's own CLI log names it:

```
failed to write tool bulk_stealthy_fetch from server scrapling to tmp file:
  ...mcp/scrapling/bulk_stealthy_fetch.json.tmp:
  The process cannot access the file because it is being used by another process
-> building toolbox: tool "mcp_scrapling_open_session" advertises an invalid parameter schema
-> Print mode: run ended with error and no response
```

`agy` rewrites every MCP server's tool schemas into **one shared directory** at startup, through
`.tmp` files. On Windows a file open for writing cannot be opened by a second process, so of N
simultaneous starts one wins and the rest fall back to a path that needs a file nobody wrote.

🔴 **The victim moves** — `agy31pro` in one repetition, `agy36flash` in the next. That is why the
previous round called it transient: its replay ran the failing invocation **alone**, which is the
one condition under which this cannot happen. *Replaying the invocation is not replaying the run.*

Fixed by spacing agy launches (`AGY_START_SPACING`, default 8 s, `0` disables). It costs nothing
on the wall clock — a channel runs 50–200 s and the cache write is over in the first few, so the
slowest channel still sets the round's length. Verified: `being used by another process` appears
**0 times** in both solo logs, **1–2 times in every** unstaggered concurrent log, and **0 times**
in all three channels of a staggered run.

### 🔴🔴 An UNLISTED tool cancels the turn. An explicitly DENIED one does not.

Measured in three arms against the live CLI:

| the tool is… | what happens | cost |
|---|---|---|
| allowed | runs | — |
| **explicitly denied** | ordinary tool error, **the model recovers and finishes** | nothing |
| **in neither list** | `Print mode: soft-denying tool confirmation`, status CANCELED | **the whole run** |

So silence is the dangerous state, not refusal — the opposite of the intuition the allow-list was
built on. A real round died this way on `jina-mcp-server/search_web_deep`: 56 s, 8 searches and
3 898 output tokens discarded because the *server* had gained a tool nobody had written down. The
same shape, on the same server, is recorded in `patch_agy_permissions.py` from nineteen days
earlier and was fixed then by adding one name.

`mcp(<server>/*)` **is** honoured, and **deny still beats it** (measured — the CLI names the rule
it matched). So the free, local, read-only servers are now allowed by wildcard, and the tools a
wildcard pulls into reach are denied in the same change. `firecrawl` and `playwright` are
deliberately **not** wildcarded: one bills per page with no ceiling, the other drives a persistent
profile holding live logins.

🔴 Still open, and now diagnosable in one line instead of one round: the shell tool `RunCommand`
is *unlisted*, so a model that reaches for it loses the run — measured again this round at 48 s
and 2 840 tokens. Denying it in the shared settings would break interactive `agy` for its owner,
so the fix belongs in the project-scoped permission layer the CLI logs as
`ApplyProjectPermissionGrants`, which has not been probed yet.

### Per-channel CLI logs — the instrument that made both findings readable

`agy`'s default log path is `cli-<YYYYMMDD>_<HHMMSS>.log`, timestamped **to the second**, so a
panel's simultaneous children computed one path and shared it — and the failing channel's record
was the one overwritten. Each channel now gets its own via `--log-file`.

🔴 **The log reader excludes the lines that are in every log.** Reading the failing panel's log
for the first time, `You are not logged into Antigravity` repeated twelve times inside one second
looked exactly like the answer. It is in **89 of 89** logs on this machine, successes included, as
is `Agent "deep-researcher" not found`. Either would have made a confident root cause with a
perfect citation. Only a log that did *not* fail can tell them apart.

### The panel ledger is an event log now, not two sets

Fourth instance of one shape in one function, and three reviewers found the hole in 1.31.1
independently: `ADD → REMOVE → ADD` was unsayable, so re-admitting a channel forced deleting
history — 1.31.1's defect with the arrow reversed. Worse, its no-churn property was enforced **by
prose**: a human had to type a magic phrase into a removal reason. `PANEL_EVENTS` is an ordered,
append-only list and the two sets are folded out of it, so churn is a structural contradiction
(two ADDs with nothing between) rather than a sentence somebody must remember to write.

## 1.31.1 — 2026-08-19

**The review panel said the 1.31.0 ledger change was a rationalisation, and it was right.**

- 🔴🔴 **9 of 11 reviewers, independently: «yes, the author is rationalising».** 1.31.0 replaced a
  disjointness assertion on the two cheap-panel ledgers with a check on the CURRENT state. The
  sharpest form of the objection (grokbuild): the replacement *is also a normalisation rule in a
  safety check's clothing* — it says nothing about whether the ledger is coherent. One reviewer
  (mimo25pro) named the concrete undetectable scenario the brief had asked for and the author could
  not produce: **a channel entering both books through churn rather than through one deliberate
  trial**, which a current-state check cannot see because the end state is identical. Another
  (spark12cont) named the property in a phrase: what disjointness was really buying is **no silent
  churn**.
- **Both halves are asserted now, and neither stands in for the other.** (a) the end state — a name
  in both books really is out of the panel; (b) the trail — a removal that cancels an addition must
  explicitly name the addition it cancels. A deliberate trial can write that sentence; accidental
  churn cannot. This keeps 1.31.0's actual fix (an added-then-removed channel is recordable at all)
  without keeping its hole.
- The lesson is the round's own, turned on its author: deleting a safety check because the reason
  it fired is inconvenient is exactly what a panel exists to catch.

## 1.31.0 — 2026-08-19

**The round about a tool whose binary was missing, and an instrument that named the last frame.**
One channel lost two consecutive review rounds. The diagnostics reported two different causes. The
event streams say the same sentence in both, and it is neither of the two that were reported.

- 🔴🔴 **`agy`'s `grep_search` tool could not find `grep`, and whether it could depended on which
  shell launched Python.** The tool shells out to `grep`; Windows has none; Git for Windows ships
  one in `Git\usr\bin`, the single Git directory that is *not* on the ordinary PATH. Measured:
  from PowerShell `shutil.which("grep")` is `None`, from Git Bash it resolves — same machine, same
  code, opposite outcomes, no message either way. New `posix_tools_dir()` locates a directory
  containing `grep.exe` (env `POSIX_TOOLS_DIR` first, then the standard install locations) and
  `_agy_env()` **appends** it to the child's PATH. Append, not prepend: that directory also ships
  `find.exe` and `sort.exe`, which would otherwise shadow the Windows built-ins for everything else
  the child runs. Nothing machine-wide changes.
- 🔴🔴 **The permission denial was a symptom, and our warning prescribed a fix that could not
  work.** In one of the two lost rounds `grep_search` failed three times first; only then did the
  model fall back to a raw shell pipeline, and *that* was denied — and on this channel one denial
  discards the entire run. The warning reported the denial and sent the reader to
  `patch_agy_permissions.py`, which cannot install a missing binary. `errors` was a de-duplicated
  list with no tool name attached, and the summary read `errors[-1]`. New `error_seq` keeps
  `(tool, message)` in the order they happened: the incomplete-output warning now names the
  **first** error and its tool, the permission warning says "this was NOT the first failure" when
  something preceded it, and a missing binary is reported as a cause in its own right.
- **`doctor` gained an `agy grep_search` check that asks the hard question rather than the easy
  one.** `shutil.which("grep")` in the doctor's own environment would pass on a machine where the
  panel is about to fail, because the doctor may itself have been launched from Git Bash — this is
  not hypothetical, it is how the first probe written for this bug reached the wrong conclusion.
  The check reports OK only when `posix_tools_dir()` found a directory on disk, i.e. when
  resolution survives a *different* launcher, and warns explicitly when grep resolves only because
  the current shell happens to supply it. It then executes grep through the env the child will get,
  because a file path is not a capability.
- 🔴🔴 **A COMMENT WAS BEING SENT TO THE VENDOR AS A PARAMETER, AND IT KILLED A CHANNEL FOR A
  WHOLE ROUND.** `orglm52` returned in 0.1 s with
  `HTTP 400 ... provider: Unrecognized key: "order_reason"`. That key was added one release
  earlier as PROSE — a note explaining why the provider order is deliberately not price order —
  and it sat in `provider_route`, which is handed to OpenRouter verbatim as the `provider` block.
  The vendor was being asked to honour a comment. **Nothing caught it because the note was written
  AFTER that release's panel had already run**, so the only channel that could have failed never
  ran again until now. Underscore-prefixed keys are now stripped before the block is sent, the plan
  prints `(annotations not sent: …)`, and a test walks the registry for any `provider_route` key
  that is neither a documented OpenRouter parameter nor an underscore annotation. Fixed and
  verified live: the channel answers again in 11.7 s.
- **A canned cause contradicted its own numbers.** The empty-answer warning said "it discarded a
  run it had already done the work for — 0 output tokens over 0 tool calls", and advised against a
  retry. For a run that died before doing anything, that advice is exactly backwards. The sentence
  is now gated on the meter it describes, and the zero case gets its own text saying a retry IS
  worth one attempt.
- **A test ledger could not record a legitimate event — third instance in one function.** The
  cheap-panel anchor asserted that `ADDED_TO_CHEAP_SINCE` and `REMOVED_FROM_CHEAP_SINCE` are
  disjoint. A channel added as a timed trial and removed when the trial answered no is two real
  events; the check made them unsayable, and the only way to green it was to delete the addition.
  Replaced with the property it was standing in for: a name in both books must really be out of the
  panel now. The comments directly above it already record two earlier instances of the same shape.

## 1.30.0 — 2026-08-19

**The round about a flag that gates more than its name says.** A channel gained a fallback model,
and the fallback would never have fired — not because it was misconfigured, but because a
*different* documented setting silently suppressed it. Most of what follows comes from measuring
that rather than reading about it.

- 🔴🔴 **New registry field `fallback_models`, and the trap that makes it work.** OpenRouter's
  `models: [primary, fallback]` array retries a different MODEL when the first errors. Measured
  across three arms holding the provider pin constant, the primary genuinely failing in each: with
  `provider.allow_fallbacks: false` the error came straight back and **the fallback model was
  never tried**; with `true`, and with the flag omitted, the fallback answered. A channel
  declaring `fallback_models` while pinning `allow_fallbacks: false` therefore has a chain that
  cannot survive the failure it exists for — rate-limiting and downtime are runtime failures.
  `selftest` refuses the combination.
  - 🔴 **The first wording of this entry over-generalised, and a reviewer of this very release
    forced the correction.** It said `allow_fallbacks: false` "suppresses model-level fallback",
    full stop. A separate arm of the same probe refutes that: with the pin set to the *paid*
    model's providers only, `allow_fallbacks: false`, the free model was dropped at **routing**
    time and the paid one answered — so model fallback fires perfectly well with the flag off.
    What the flag governs is whether any further attempt happens after a **dispatched** request
    fails upstream. The disconfirming arm was in hand the whole time and went unreconciled.
- 🟢 **The plan prints the chain before the round, and the report names which model answered.**
  A vendor-chosen model substitution is the same event as the `--set` substitution that once ran a
  whole round on the wrong checkpoint, and the only reason that was ever noticed was a printed
  line.
- 🔴 **`glm-5.2` now leads with the free tier and falls back to paid.** Spelled out in the
  registry because the word "free" hides three things: the free variant is served by a single host
  at **4-bit** quantization (the paid pin uses 8-bit), its context is 256K rather than 1M, and a
  free tier's price *is* the training grant. It is also rate-limited on a shared pool — two probes
  minutes apart both got `429 … upstream_provider_shared_pool` — so the realistic steady state is
  frequent fallback to paid.
- 🟢 **The expensive OpenAI channel moved from GPT-5.6 Terra Pro to GPT-5.6 Sol Pro**, keeping
  every lock (off by default, explicit-only, separate spend acknowledgement). Terra's discount had
  lapsed — its pinned endpoint went from `$1/$6` to `$2/$12` with `discount: 0`. Its measured
  spend figures were **not** inherited onto the new model; they are labelled as another model's
  and as a floor, because the plan prints them and "measured" must not come to mean "measured on
  something else".
- 🟢 **`cost: "expensive"` now belongs to more than one channel.** It decides whether the plan
  prints a cost line at all, and it had been carried by a single channel while the one with the
  only measured runaway in this project's history was tagged the same word as a $0.10 channel.
- 🔴 **The plan explained every skipped channel except the ones that are simply off by default** —
  including the most expensive in the registry, which printed a bare `[skip]` with no reason.
  A reader could not tell "off by default" from "filtered out by your flags" from "broken".
- 🟢 **A test that asserted an exact source line now derives its expectation.** It went red on a
  rename, correctly, but its only available repair was to paste the new name in — after which it
  would have passed while asserting nothing. It now checks that *whatever* the registry marks
  explicit-only is absent from the published tree, and that no exclusion names a channel that no
  longer exists.
- 🔵 **Note for anyone reading a vendor catalogue:** the `/models/<slug>/endpoints` response no
  longer carries `supported_reasoning_efforts`, `default_reasoning_effort` or
  `supports_native_web_search`. The effort ladder still exists — on the per-model object at
  `/models` — so "the vendor removed it" is the wrong reading. A field missing from one endpoint
  is not a field missing from the API.

## 1.29.0 — 2026-08-19

**The round about a record that survives being interrupted.** 1.28.0 made the run's record
crash-proof by writing it twice; nine of the twelve reviewers of that change independently pointed
out that it had, in the same stroke, made a crash *invisible*. This release closes that, and the
things found while closing it.

- 🔴🔴 **A crash during the citation audit used to leave no `diagnostics.json` at all — a loud,
  unambiguous signal. Since 1.28.0 it left a complete-LOOKING record missing only the audit, and
  nothing said so.** The payload now carries `record_status.complete`, false on the early write,
  and `REPORT.md` renders a banner at the very top when it is false. "The audit found no
  citations" and "the audit never ran" must not render the same way.
- 🔴🔴 **The two writes were not atomic.** `open(path, "w")` truncates before it writes, so an
  interruption during the *second* pass could destroy the good record left by the first — a new
  way to lose the very thing the double write exists to protect. `diagnostics.json`, `REPORT.md`
  and `HANDOFF.md` now go through one `_atomic_write`: sibling temp file, `fsync`, `os.replace`.
- 🔴 **`HANDOFF.md` overstated its own guarantee.** It said it was built "from `os.listdir`,
  never from the run's own records" — in a sentence that also promised to list "files on disk that
  no channel record claims", which needs those records. Four reviewers refuted it from its own
  second half. The code always did the join; the prose now says so: the filesystem is
  authoritative for what exists, the records for what was attempted, and the disagreements
  between them are the manifest's most useful output.
- 🔴 **`write_handoff` was being passed `panel=` and `started=` and read neither.** `started` now
  separates files older than the run — a previous panel left in a reused `--out` folder — onto
  their own line, excluded from the read-cost total instead of billed to this round. `panel` now
  appears in the resume prompt, so a fresh context can tell an excluded voice from a failed one.
- **Answer files pin `newline="\n"`.** The same review is now the same bytes on every platform;
  Windows text mode used to expand every `\n`, which is why `bytes` and `answer_bytes` had to be
  documented as "expected to differ". They now agree, so a future divergence is evidence of a
  short write rather than a footnote.
- **The read-cost estimate keeps `bytes // 4` and now ships its measured error band.** Three
  reviewers called the divisor a 2–3× underestimate on Cyrillic and two demanded `bytes // 2`.
  Tokenising 17 real files with `tiktoken o200k_base` put the true ratio at **3.48–4.64 B/token**,
  with the two most Cyrillic-dense files at 4.11 and 4.25 — indistinguishable from English prose.
  Taking that advice would have doubled the estimate and deferred panels that fit.
- **The removals register could record a demotion but not a retirement.** It required that a
  channel removed from the cheap panel still exist in the registry, so the first genuinely
  deprecated vendor model would have failed the suite forever. A reason beginning `RETIRED` now
  relaxes that requirement, and a mirror check asserts a retired name really is gone.
- 🔴 **The Antigravity channel had been sending an argument value the CLI never accepted.** `agy`'s
  `--mode` enum is `accept-edits|plan`; we passed `default`, so every call printed
  `warning: unrecognized --mode value "default"` to stderr and exited 0. In this release's own
  review round that warning *was* one channel's entire 74-byte answer file. `--mode` is no longer
  passed at all, which is what "default" was trying to say. The self-test line that had locked the
  bad value for three releases is replaced: **a test that pins a vendor's argument value cannot
  tell "we chose this" from "the vendor rejects this".**
- Self-test: **617 checks**, including a new suite locking the above and one class-level check —
  `answer_bytes` is assigned in exactly one place in the file, so no dispatcher can forget a field
  it is not permitted to set.

## 1.28.0 — 2026-08-19

**The round about being readable. Every fix here started as a user reading an artifact this
harness wrote and drawing a conclusion the data did not support.**

- 🔴🔴 **`REPORT.md`'s model table listed channels that never ran.** The section headed
  *"Which model actually answered"* iterated the whole registry, so a cheap-panel run printed a
  row `| codex | GPT-5.4 | xhigh |` for a channel that was never launched — and the operator
  read it and asked why codex had been used. The "not run" verdict existed three screens below,
  in a different table, which is a footnote to a false headline rather than a correction. Both
  telemetry tables now contain only channels that ran; the rest are named once, in a sentence
  containing the words **NOT RUN in this round — no request was sent and no model answered**.
  *A table headed with a factual claim may only contain rows for which the claim is true.*

- 🔴🔴 **A channel that produced a 45 KB review reported no size, in six consecutive panels.**
  `bytes` was set independently inside eight dispatcher functions and the ninth — the Spark
  transport — never set it, so every report showed `| spark12cont | OK | 228 | … | - |` beside a
  full review and the run log printed no size line for it at all. The operator concluded the
  channel was broken. It was not. The count now comes from **the write itself**: after the answer
  file is written, the record gains `answer_file` and `answer_bytes` (`os.path.getsize`), which
  no future channel can forget. `bytes` is kept as the model's payload length, and the two are
  documented as different quantities — on Windows the file is larger by exactly its newline
  count. *A fact that N code paths each promise to record is a fact that will be missing from one.*

- 🔴🔴 **`HANDOFF.md`: what the round produced, and what reading it costs.** Built from
  `os.listdir(outdir)` — never from the run's own records, because a manifest derived from the
  records inherits whatever the records already got wrong. Lists every answer file with its size,
  an estimated token cost to read it, and whether it ends with the end marker; then the total;
  then files on disk that no channel record claims; then channels that ran and wrote nothing; then
  a ready-to-paste prompt for a fresh context. Written for a measured failure: one round left
  317 KB across three reviews — including its largest and most expensive — unopened, and reported
  a channel count that was wrong in both directions. The harness states the price and **does not
  decide**: it cannot see how full the caller's context is, and guessing would be asserting a fact
  it has no instrument for.

- 🔴🔴 **`diagnostics.json` and `REPORT.md` are written BEFORE the citation audit, then again
  with it.** A panel that spent $3.97 and wrote 17 answers left no machine-readable record at
  all: the process ended in the gap between the last cost line and the first line of the audit,
  after everything the record needed had already been computed. The only thing that failed was
  the writing, and it failed because the write came last. The audit is additionally wrapped in
  `except BaseException` — its docstring promised it never raises, and prose does not enforce
  anything. *A record only written when nothing goes wrong is a record of rounds that did not
  need one.*

- 🔴 **`reasoning_meter` was the fourth field in the two-counters family, and it was fixed one
  line below the third.** `usage` is the last tool round's object; the record's
  `reasoning_tokens` became a sum in 1.27.0 and this meter kept reading the last round — nine
  channels measured, disagreeing by up to 4.4× (23 793 vs 5 399). Worse than its predecessors
  because this field's declared job is to *prove* a depth knob moved, so it quietly grades a
  working knob as inert. Now reports the summed value with the last round's beside it, under
  names that say which is which. The single-response xAI call site deliberately does not sum,
  with a comment saying why: *a class fix applied where the class does not hold is its own defect.*

- 🔴 **Three diagnoses now read fields the harness had already captured.** An empty answer with
  `finish_reason=tool_calls` is named as **NO ANSWER TURN** — the model ended its turn asking for
  another tool call after the loop stopped granting them — instead of "the connection produced no
  content and gave no reason", which was printed over a record that carried the reason. An answer
  whose text begins with raw `<tool_call>` markup is named as such, instead of drawing a
  "short answer" note and a transport-corruption note that both described something else. And a
  channel graded FAILED *solely* because its end marker is not the last line, over ≥2 000 bytes
  with no other complaint, now reads **⚠ UNVERIFIED — text present, read it**; the `ok` gate is
  unchanged, but "do not parse it" had been printed over a 46 KB review with 11 live citations.

- 🔴 **`doctor.py --online` re-reads provider prices.** Two channels pinned a provider route with
  `allow_fallbacks: false` and a hard-coded order chosen four days earlier from live rates. The
  provider ordered *first* had gone from $0.41/M to $1.69/M — 4.2× — and was the only one of
  three carrying no discount while its siblings carried 60.1% and 10%. Both pins now list only
  discounted providers, cheapest first. The new check found the second channel by itself, within
  a minute of existing. *A registry entry that hard-codes a price ordering is a document
  asserting a mutable value, and it rots exactly like prose — silently, while reading as a
  measured decision.*

- **The OpenRouter ledger line no longer states an invariant it does not have.** It used to
  declare flatly that the two money meters agree whenever they happened to match; across four
  measured rounds they disagreed in three, once by $1.18. It now says they matched *this round*
  and names the largest measured gap.

- **`ordeepseekv4pro` moved from the cheap panel to standard** (it remains reachable, since
  standard includes cheap). It was the cheap panel's single most expensive member — $0.77 of one
  $3.97 round — and a "cheap panel" whose dearest member costs more than the next three together
  is a label that does not describe the thing. Two `role: code` voices remain in cheap.

- **The self-test gained a removals register.** Additions to the cheap panel had a named home
  where each must state why; removals had none, so the only way to record one was to delete a
  name from the anchor set — the exact edit the anchor exists to forbid. 599 checks, including a
  22-check suite locking everything above.

## 1.27.0 — 2026-08-17

**The failure the vendor states, not the one the canned text assumes — and the shipped registry
no longer carries the author-only rationed channel.**

- 🔴 **`finish_reason` is now read off the stream and recorded on every OpenAI-protocol
  channel.** It was on the final chunk of every round and discarded, so a provider that CUT an
  answer (a 32 KB review ending mid-heading with no end marker) was indistinguishable from a
  model that chose to stop. `finish_reason=length` beside a missing marker now names the cutter
  outright: the binding ceiling is the provider's, and raising `max_tokens` on our side cannot
  help. OpenRouter's `native_finish_reason` (the vendor's own spelling) rides beside it.
- 🔴 **The empty xAI answer now splits into its two real causes.** One warning text used to
  cover both shapes with a budget-exhausted diagnosis; a measured instance spent 5% of its
  budget and the printed cause still blamed the budget. "OUTPUT BUDGET EXHAUSTED" (tokens
  actually gone) and "VENDOR ENDED THE TURN MID-LOOP" (the server-side agentic runtime ended
  the turn with no message item, budget largely unspent — the 4th measured instance of that
  class across three vendors) are now distinct warnings with distinct fixes, and the vendor's
  `response_id` is recorded for post-mortem retrieval.
- 🔴 **`reasoning_tokens` was read from the LAST tool round while `reasoning_chars` beside it
  summed every round** — the same two-counters defect this project fixed twice on neighbouring
  fields (`usd`, then `cached_in_tokens`). A free-tier review printed reasoning_tokens=26 next
  to 4 948 chars of visible reasoning, and the 26 nearly bought an "inert knob" conclusion; a
  3-arm probe showed the knob moving (181 vs ~102 tokens). Summed now.
- **The rationed strategy channel is deleted from the shipped registry**
  (`PUBLISH_EXCLUDE_CHANNELS`). Its three lock rungs — off by default, named-by-name only,
  explicit spend acknowledgement — were each walked deliberately, and the only lock that
  survives a determined user is absence. Groups are pruned in the same build step; naming it
  now returns the registry's own unknown-channel error. (Honest limit: the model remains in
  the public catalogue and can be re-added by hand; this removes the default availability,
  not the knowledge.)
- **`doctor` now checks every key the registry's enabled channels need, not just the first
  channel's** — derived from the registry and the provider table, resolved through the same
  `_env_key` the harness uses, so the rotated-key divergence warning appears there too. It
  used to report the Spark key and stay silent about the one key a kit install actually has.
- The OpenRouter Grok twin is enabled on the author's machine too (both transports of one
  model): the direct xAI channel's mid-loop deaths all happened inside the vendor's
  server-side loop, and on this transport the harness drives the tool loop client-side.
- Self-test suites are world-aware: a shipped tree asserts the rationed channel's absence,
  the working copy asserts its locks.

## 1.26.0 — 2026-08-17

**Reviewers may now volunteer what nobody asked, and a rotated key can no longer hide behind a
stale shell.**

- **New: the UNASKED section, appended to every channel's system layer on every round** (not on
  `--ask`, which is a lookup). Reviewers are asked to end with anything important the brief did
  not ask about — a wrong assumption, a risk, a better alternative — items they would defend,
  with an explicit "nothing beyond the questions" allowed so the section cannot manufacture
  content. This was a brief-writing habit before; the R46 panel's hand-written version of the
  same question returned four findings that shipped the same round, which is the argument for
  making it structural.
- 🔴 **A key rotated with `setx` was masked by the stale process environment.** `_env_key`
  prefers the process copy (an inline override must keep working), so every already-running
  session kept sending the dead key and the failure wore the vendor's clothes — HTTP 429 on a
  key replaced minutes earlier. The helper now prints one warning per variable per run when
  the process copy and `HKCU\Environment` disagree, naming the fix (restart the shell). The
  two remaining inline registry readers (Spark's, Gemini's — the channel that hit this) were
  replaced with `_env_key`, so the warning covers every key.
- 4 new self-test checks (562 source / 526 kit).

## 1.25.0 — 2026-08-16

**Documents by reference for the command-line reviewers, and the round now surfaces the two
facts its own table used to bury: a reviewer that grounded nothing, and what the round really
cost the OpenRouter key.**

- **New: `--attach FILE` and `--attach-dir DIR`.** One document, two delivery modes decided by
  what a channel can physically reach: CLI channels (codex, agy, grok build) receive the
  **absolute path** and read it from disk themselves — so they can also consult surrounding
  material — while API channels receive files **inlined** and are told folders exist and are
  unreadable, rather than being left to imagine reading them. The read-only contract rides in
  the brief (the measured strong position) AND is mechanical per channel: codex runs in its
  read-only sandbox, agy behind its permission allowlist, grok build with read tools granted
  only in refs mode and no write tool in any mode. Attached files are secrets-scanned exactly
  like the brief — a planted key in an attachment refuses the round with no override — and
  folder scans print every skipped file by name. Verified by execution on all three CLI
  channels: each opened the attached file, quoted its contents verbatim, and read the
  supporting folder. 🔴 The plan prints the trade every run: refs mode TRUSTS the attachment,
  because a hostile document can steer a reviewer's read tools.
- 🔴 **A channel with working web access that cites nothing now says so.** A real round produced
  three reviews containing literally zero URLs — with search configured, result annotations
  attached, and a fetch tool offered — and the only trace was a `fetches: null` nobody could
  interpret. The first human theory was a broken internet. It was not: the models answered
  from the brief plus training data. Now: `fetches` distinguishes 0 (tool offered, unused) from
  null (not offered); a `ZERO WEB GROUNDING IN THE TEXT` note names the fact and what it means;
  and the run-summary depth field (`depth=`, `thinking_level=`) prints on the kinds that lacked
  it.
- **New: the OpenRouter KEY ledger as a cross-meter.** When any OpenRouter-billed channel runs,
  the harness reads `GET /api/v1/credits` before and after and prints the account's own delta
  beside the sum of per-response `usage.cost` fields, plus remaining credits. Two meters over
  one spend, because this project has already measured what one wrong meter does ($12.08
  printed as $0). Search fees bill outside `usage.cost`, so a small gap is normal and the line
  says so.
- **Measured on the live endpoint: `x-ai/grok-4.20` via OpenRouter does not reason AT ALL unless
  asked** — 0 reasoning tokens, sub-second answers, and wrong arithmetic on the control probe —
  and this kit's `orgrok420` reasoning budget is the switch that turns it on (973–1419 tokens,
  correct answers). All enabled forms land in one band: the model has one depth, so nothing
  deeper is being missed. Same shape confirmed on `ormimo25pro` (0 vs 1638). Both channel notes
  now carry the measurement instead of an inference.
- `environment_report` derives its CLI list from `CLI_RESOLVERS` — it was a frozen three-name
  tuple, blind to the grok binary one release after 1.24.1 fixed exactly this class in doctor
  and the preflight. `report.py` derives its Environment version rows the same way, and its
  depth column now renders `thinking_level` and budget-form knobs instead of `-`.
- 23 new self-test checks (refs mode end to end including the attachment secrets gate, the
  meters, the report columns).

## 1.24.1 — 2026-08-16

**1.24.0 turned the Grok Build channel on and shipped it broken for everyone except the author.
Asked "would a colleague's install actually work?", the answer was measured rather than assumed —
by pointing `GROK_BIN` at a path that does not exist — and it was no.**

- 🔴🔴 **The channel CRASHED instead of degrading.** A missing binary produced a raw
  `FileNotFoundError` in the operating system's own language, was reported as
  `(no stock diagnosis)`, and exited 1. `codex` and `kimi` have had a `except FileNotFoundError`
  guard for months returning `binary not found: <path>`; the fourth CLI kind was added without
  it. Now identical to its siblings — verified by running all of them with a bad path and
  comparing: one problem each, no crash, same wording.
- 🔴 **The advice named every `<CHANNEL>_BIN` variable except the one that would have helped.**
  The text listed `CODEX_BIN / AGY_BIN / HERMES_BIN`, so the single channel that failed was the
  single channel not offered a fix. The comment above that line had already predicted this —
  "repeating a frozen list here could only ever go stale" — and then froze a list. Derived from
  `CLI_BINARIES` now.
- 🔴🔴 **`doctor.py` checked two literal binaries and was blind to half the command-line
  channels.** It knew `codex` and `agy`; it did not know `hermes` (added six weeks earlier) or
  `grokcli`. So the one command a confused user would run reported a clean bill of health while
  a channel failed every round. Derived from `CLI_RESOLVERS`; it now reports four.
- **A first attempt at the fix printed the same diagnosis twice** — the error string and an extra
  `warnings` entry both matched the same pattern. Caught by comparing against `codex` side by
  side rather than by reading the output alone. A channel that reports a failure differently
  from its siblings is a reporting bug even when every fact in it is true.
- **Six new checks** make a fifth CLI impossible to half-wire: the two halves of the CLI registry
  must name the same kinds, every CLI kind in the channel registry must have a resolver, the
  missing-binary advice must name every variable, `doctor` must not go back to literals, and the
  grok channel must keep its guard. **534/534.**
- **Documentation.** `INSTALL.md` had no Grok Build section at all and `TROUBLESHOOTING.md` did
  not mention it once. Added: install and sign-in, the `GROK_BIN` fallback, why the three shipped
  flags must not be undone, a "command-line reviewer is not installed" entry, and the symptom
  that is hardest to recognise — a few hundred bytes of *planning* narration and
  `stopReason: cancelled`, which is a denied tool and not a lazy model.

## 1.24.0 — 2026-08-16

**A channel that "would not finish a long review" was being denied a tool, and three rounds of
explanation never looked at the event stream. Grok Build shipped disabled in 1.23.0 with a note
listing four experiments and concluding "the flags were never the cause". The flags were exactly
the cause. One run with `--output-format streaming-messages-json` produced the answer that four
arms of guessing had not.**

### The root cause, and the two theories that were wrong before it

- 🔴🔴 **`stopReason: cancelled` meant a DENIED TOOL, not a model that would not sit still.** The
  turn ends on a `tool_result` carrying `is_error: true` and the literal text
  *"User cancelled the execution for tool `web_fetch`"*. One denied tool discards the entire turn
  — the same failure the agy channel has documented since 2026-07-31, on a different binary and a
  different vendor. `--output-format json` shows only the final stopReason, which is why three
  rounds of theories all sounded plausible and none was checked.
- **Two refuted theories, recorded because they cost a round each.** The agent is literally named
  `grok-build-plan`, so plan mode was the obvious suspect: `--no-plan` changed nothing. The system
  prompt says "an interactive CLI tool that helps users with software engineering tasks" and
  "communicate concisely", so the persona was the next suspect: `--system-prompt-override` with a
  reviewer persona changed nothing (3 turns, still cancelled).
- **Denial 1 — the HOST, isolated with one variable.** Same mode, same tool, same prompt shape:
  `dontAsk` + a non-x.ai host → cancelled; `dontAsk` + `docs.x.ai` → `end_turn`. That is why a
  short smoke test passed in 1.23.0 while every review failed — the smoke test only ever fetched
  the vendor's own documentation, and reviewing means reading somebody else's.
- 🔴 **The grant is spelled differently from the allowlist, and the wrong spelling is silent.**
  `--allow WebFetch` grants it; `--allow web_fetch` is accepted and grants nothing; `--tools`
  requires the snake_case form. Same tool, two conventions, no error either way.
- 🔴🔴 **Denial 2 — `--tools` does not bound the MCP gateway.** After seventeen successful fetches
  the model called `search_tool` and then `use_tool`. The allowlist named three tools and the
  model still had two more, because those are not built-ins. They are now REMOVED with
  `--disallowed-tools` rather than granted: `--permission-mode auto` also completes, and is not
  used, because the CLI loads the user's MCP servers in headless mode with their credentials and
  the entire input to this channel is an untrusted brief.
- **Result:** the same 13.6 KB brief that produced 158 bytes now returns **31 178 bytes**,
  `end_turn`, marker on the last line, zero denied tools, 26 fetches, 14 turns, 433 s.

### A security claim from 1.23.0 that was false

- 🔴🔴 **`--cwd` bounds where the agent STARTS, not what `read_file` can OPEN.** 1.23.0 granted
  `read_file`/`list_dir`/`grep` with the comment that they were "harmless here only because
  `--cwd` is a neutral empty directory". Measured with exactly that cwd in force, `read_file`
  served a file out of `~/.grok/skills/`. Removed; the successful run above had them removed, so
  no capability was traded for the fix.

### A false positive our own zero-false-positive check could not have found

- 🔴 **`transport_damage()` could not tell a damaged answer from an answer ABOUT damage.** 1.23.0
  measured its false-positive rate as zero across 14 real answers — honestly, but none of those
  answers had any reason to write a broken bracket. The first review that did — Grok Build's first
  working output, reviewing the corruption bug itself — tripped it with 7 orphan closers, every
  one a backticked quotation of a damaged statutory citation. Fenced blocks and inline code spans
  are now stripped before counting. Validated both directions: the genuinely corrupt answer still
  reports exactly 35 missing, the review about corruption comes out clean, and the real 14-answer
  round still flags exactly 1.

### Settings

- **Page-fetch budget 8 → 11 per channel.** The note arguing for 8 was corrected rather than
  deleted: the runaway is bounded by BYTES, not CALLS — `FETCH_RUN_BUDGET` (1 000 000 cumulative
  per channel per review) and `FETCH_MAX_BYTES` (400 KB per page) already cap the worst case at
  about two and a half maximum-size pages regardless of the call count.
- **Default panel `standard` → `cheap`.** Offered and declined twice before; taken now. The plan
  printer is symmetric, so every cheap run prints `--panel standard would ALSO run: codex,
  kimik3, qwen38max, spark11` before anything is spent.
- **Personal-identifier gate default warn → off**, with `--warn-pii` to restore the itemised list
  and `--strict-pii` to refuse. Secrets are unchanged: a hard refusal, no override at any setting,
  verified by a negative control that still exits 3 with the identifier gate off. "Off" prints one
  summary line rather than nothing — a gate whose output is indistinguishable from a crashed gate
  is worse than no gate.
- **`goog36flash` / `goog37flash` `max_tokens` 60000 → 65536**, the vendor's declared
  `outputTokenLimit`. 🔴 The negative control fired on the way: `/v1beta/interactions` accepts
  `max_output_tokens: 99000000` with HTTP 200, so acceptance proves nothing about this endpoint.
  The field was confirmed live by the meter instead — output tracked the cap across two
  order-of-magnitude-apart values on both models.

### Tests

- **528/528.** Twelve checks went red on the panel change, every one against correct code: they
  derived the expected set from `enabled` alone rather than from `default_panel`. Two further
  distinctions are now explicit — `--only <group>` crosses panel boundaries because naming is
  explicit selection, and "default-off" in the non-resurrection invariant means `enabled: false`,
  not "outside the default panel".

## 1.23.0 — 2026-08-16

**A vendor was caught silently deleting characters from its own answers — 35 of them from one
26 KB legal review, turning `INA § 208(a)(2)(D)` into `INA § 208(a)2)(D)` — while every check
this harness had reported the review as healthy. That is the failure this whole project exists to
prevent, found in the one place nothing was looking: not whether the answer arrived, but whether
it arrived intact.**

### The corruption, and why nothing saw it

- 🔴🔴 **A channel's text can be wrong without anything being missing.** End marker present, byte
  count healthy, `ok` true, citation audit content — and 35 `(` gone. Five arms isolated the
  cause: no tools → clean; tools offered but the search never fired → clean; **search actually
  running and streaming → corrupt**; the same search unstreamed → clean, twice. The damage was
  already on the wire, proved by reconstructing the answer from raw SSE frames in a program
  sharing no code with the harness, and it sat exactly on a frame boundary
  (`'  INA 2'` | `'08(a)'` | `'2)(D)'`). So it is the vendor's stream framing during its citation
  post-processing, not our assembler.
- **Streaming is now a per-provider choice** and the affected channel runs unstreamed. Measured
  44.4 s and 42.3 s unstreamed against 53.9 s streamed, so nothing was traded for it.
- **`transport_damage()` runs on EVERY channel**, at the single point where each answer is written
  to disk — keyed on the data, not on a call site, so a channel added next month is covered
  without anyone remembering. Replayed over the real 14-answer round it flags exactly one answer:
  the corrupt one. **Zero false positives.**
- It is a NOTE, never a warning. `ok` is `not warn` everywhere in this codebase, so a warning
  would throw away a 26 KB usable review over 35 characters, and an unpaired bracket in prose
  would fail a perfectly good one. Same judgement the citation check already makes.

### Grounding evidence that was collected and never shown

- 🔴 **The "actually opened" column read one field while the record carried three.** Channels
  whose VENDOR does the opening store it in `vendor_opened`, so they printed `-`, which the
  paragraph underneath explained as "reports no tool telemetry, grounding unknown". In one real
  round that mislabelled the three channels where grounding was actually provable: 50 citations
  with 10 pages opened, 3 with 3, 13 with 2. They now print `N — VENDOR-STATED`, deliberately
  **not** summed with harness-fetched counts — testimony and evidence stay in different grades.
- **A new column shows the vendor's own citation count**, which disagreed with the URLs in the
  prose on seven channels in that round (49 annotations against 2 URLs on one of them). A wide
  gap is not misconduct; it means the model read sources and wrote about them without linking, so
  the citation audit has almost nothing to check.
- The report's TIER row printed the word you typed rather than the tier that ran, so a round
  launched with the retired `--tier strategic` was filed under a name that has meant nothing
  since the tiers were collapsed. It now prints both.

### Two channels

- **Grok 4.6 through xAI's own CLI, on a subscription** — session-authenticated, no API key, free
  at the margin like the other CLI channels. Ships at `xhigh`, the top of the ladder the vendor
  publishes for this model, proved from the meter rather than from the flag being accepted:
  `low` produced [828, 1697] reasoning tokens over two runs and `xhigh` [1918, 4089] — disjoint.
  An invented effort value is rejected locally by this CLI, which is not true of every CLI here.
  🔴 It reads `CLAUDE.md` and `AGENTS.md` from its working directory upward, so it is launched in
  a neutral directory; its machine-wide rules directory cannot be neutralised by any working
  directory and is therefore counted in the preflight on every run.
- **GLM 5.2 via OpenRouter**, pinned to three providers already proven reachable on this account.
  🔴 **The gateway renames the depth ladder.** The vendor's own documentation says the top rung is
  `max`; the gateway's catalogue calls the same rung `xhigh` and defaults a rung below it. Both
  are correct for their own surface, and a channel that copied the vendor's spelling would be
  sending an unknown value. `max_tokens` is the **minimum** across the pinned providers, not the
  best of them: they disagree, any of them may serve the call, and asking for more than the
  smallest allows is a 400 that would read as a channel failure.

### Tests

- The ladder check read only the nested spelling of `effort`, so it would have silently skipped
  every CLI channel that declares a ladder — passing green while covering nothing.
- The cheap-panel roster test equated "what the owner dictated" with "the current roster", so
  every legitimate addition went red and trained the reader to edit the expected value. Split
  into an anchor that may never shrink and a named additions list, each entry stating why.
- The vendor-concentration test asserted which panel escalates. Adding two channels correctly
  diluted the largest bloc below the threshold, and the pinned test called that a regression. Now
  derived from the actual seat share.

## 1.22.0 — 2026-08-15

**Depth stops being a choice: every channel runs at the maximum its own vendor accepts, in every
mode, and only the number of reviewers differs. Two channels were found below their ceiling, one
had been silently truncating itself for a whole round, and the most expensive channel in the
registry turned out to be startable by two vendor words nobody thought of as naming it.**

### Depth is maximal everywhere, and it is asserted rather than claimed

- 🔴🔴 **One tier.** `strategic` and `deep` are now aliases of `max` and still parse, so no
  stored command breaks; the plan prints which word it honoured. `quick` is still refused by
  name. The pair that survived from four differed, at the end, in a timeout and two multipliers —
  depth was already identical on Spark (`xhigh`; `max` returns 400, re-probed with an invented
  value as the negative control), on the Gemini CLI, on the direct Gemini API, and on the xAI
  model that refuses the field at every value and placement. **A knob whose range shrinks to a
  point every time the underlying values improve is not a knob.**
- **Each channel declares its own ceiling** — `supported_efforts` (highest first) for the
  OpenRouter models, `thinking_levels` for the direct Gemini ones — and the self-test asserts the
  configured value is the top of that list. A vendor adding a rung is now a red test rather than
  a silent shortfall.
- 🔴 **Two channels were below their ceiling.** One ran `high` where the catalogue offers
  `xhigh`. The other sent an explicit reasoning-token budget to a model that does not support
  token-budget reasoning at all, so the gateway converted it to roughly *medium* — on a model
  whose own default is *max*. That setting had been added to stop a real failure and it worked;
  what had changed underneath was a later measurement showing the effort ratio is a **ceiling,
  not a reservation**, which makes a generous `max_tokens` sufficient on its own.
- **`max_tokens` follows one rule now:** `min(the vendor's declared max_completion_tokens,
  131072)`. Raised on eight channels.
- 🔴 **A panel may never change depth** — asserted by resolving every panel and comparing every
  surviving channel's depth fields against the unfiltered plan.

### The empty answer that was really a truncation

- 🔴🔴 **`OUTPUT BUDGET EXHAUSTED BY REASONING`**, a new and specific diagnosis. On these
  protocols `max_tokens` bounds reasoning *and* answer together, so a hard brief can end with the
  trace having consumed the whole allowance and no answer written. Measured: 766 seconds, 60,002
  reasoning tokens against a 60,000 cap, zero bytes — reported at the time as *"the provider sent
  no error event and gave no reason"*, **while the reason sat three fields away in the same
  record**, and with stock advice ("lower the tier") that changed nothing on that channel. An
  equivalent diagnosis had existed on a sibling transport since 1.9: it was written for the
  channel that failed rather than for the class, so the identical failure met the generic
  sentence again nine days later.
- The detector reads the **last round's** usage, never the sum: output tokens accumulate across
  tool rounds and legitimately exceed a per-call ceiling, and a gate that fires on healthy runs
  teaches you to ignore the whole category.

### A group word no longer starts a channel that ships off

- 🔴🔴 **`explicit_only`.** A channel may declare that it runs only when something names *it*.
  `enabled: false` was not a lock: `--only` overrides it by design — that is the documented
  opt-in path — and `--only <group>` reached the most expensive channel in the registry through
  **two** different vendor words. The plan then described it as "named explicitly", which was
  false, because by that point the pipeline could no longer tell a group from a name. The gate is
  computed from the words **before any group is expanded**, and enforced at a single choke point
  so that adding a third selection path later cannot reopen it.
- 🔴 **The same rule now covers every default-off channel, and it closed a money bug.** Testing
  the phrasings a user actually types, «только грок» resolved to *two* channels — the direct
  vendor key and its OpenRouter twin, which ships disabled precisely because the direct key
  exists. Two bills for one voice. The registry already contained this argument, written about
  panels and never carried across to groups.
- Naming still works, in both flag and prose form, and that half is tested just as hard: **a lock
  nobody can open is an outage, not a safeguard.**

### Words people actually type

- **«запусти все» now selects the standard panel.** It named nothing before and died with "no
  channel matched" — the most natural way to ask for everything was the one sentence the router
  could not read. Safe where `full` was not: it cannot be mistaken for a depth word, and there is
  no depth axis left to confuse it with.
- **«включая» / «including» are instruction words now.** The sentence that authorises the opt-in
  channel by name was itself a hard route error until this release.
- A bare name with no instruction word still refuses rather than guessing between "only that one"
  and "that one as well" — two very different bills — but the refusal now lists all four modes
  instead of three.

## 1.21.1 — 2026-08-15

**The last three reviewers of the twelve landed after 1.21.0 was tagged, and two of them found
the same thing: a `--panel` that is accepted and then not applied. Both paths failed in the
expensive direction and printed nothing, which is the inverse of this project's own rule.**

- 🔴🔴 **`--panel X` against a registry with no `panels` was accepted and ignored.** argparse
  takes its `choices` from the registry and falls back to `None` when that file cannot be read,
  so the flag stayed spellable while `if reg.get("panels")` skipped every filter — a flag
  accepted, a narrowing not applied, and the round running EVERY enabled channel while looking
  restricted. Now a hard `RouteError`. **Two reviewers, independently.**

- 🔴🔴 **A near-miss panel word was silently dropped.** «дешовая панель без grok» — one
  transposed letter — matched no alias, so the word vanished, the channel exclusion was honoured
  normally, and the round ran the DEFAULT (expensive) panel with no message at all. A route that
  looks like it names a panel (the head noun `панель`/`panel`, or a token starting like one of
  the aliases) and matches none is now refused, listing the words that do work. The stems are
  derived from the alias table, so they cannot drift away from it. **Two reviewers.**

- **The vendor-concentration share is printed for every panel; only the 🔴 escalates.** The
  first draft printed the line only above 50%, so moving from `cheap` (google 6/11 = 55%) to
  `standard` (6/15 = 40%) made the warning DISAPPEAR while the same vendor still held three
  times the next bloc — and a warning that vanishes reads as "fixed".

- **`measured_usd` filled from the first real review, and the ceiling's arithmetic corrected
  twice.** The entry said "$2.00 sits 6–16× above a normal round" and then cited *probe* calls
  of $0.0002–$0.0006, against which $2.00 is 3000–10000×: a ratio quoted beside a denominator
  that does not produce it. The measured figures are now $0.1334 for a 93 KB review with four
  page fetches (15×) and $0.0256 for a small one (78×). The number survived both corrections and
  its justification was wrong both times — which is the argument for writing the arithmetic down
  rather than the number.

- `SKILL.md` no longer calls the cheap panel "sub-$1/M": Novita, one of the three allowed
  DeepSeek hosts, is $1.168/M.

- **Round outcome, for the record:** 11 of 12 channels returned a verified review;
  `mimo25pro` produced empty output with no error event from the provider. Cost reported by the
  vendors: **$0.2624** across the four channels that report one (grok420 $0.1029,
  ordeepseekv4pro $0.1334, orgemini37flash $0.0191, ornemotron3ultra $0.0070 — the "free"
  channel's price is its Exa searches). Eight channels report no price; that total is a floor.

## 1.21.0 — 2026-08-15

**Two axes instead of one. `--tier` has always answered "how deep does each reviewer go"; the new
`--panel` answers "who is in the room". A cheap panel of eleven voices costs cents; the standard
panel adds four more VENDORS, which is what it is really selling. Plus an eighth vendor family:
DeepSeek V4 Pro.**

- 🟢 **`--panel cheap|standard`.** Membership is declared per channel (`"panel": "cheap"`) and
  the ladder in a new `panels` object, so `standard` INCLUDES everything `cheap` has — «standard»
  has to mean *what normally runs*, and the default is bit-for-bit the behaviour that shipped
  before panels existed. Composes freely with `--tier`: `--panel cheap --tier deep` is few voices
  thinking hard. Russian route words work too (*«дешевая панель, без grok»*).

- 🔴🔴 **A panel FILTERS DOWN and never enables anything, and that is the whole design.** `--only`
  deliberately resurrects a channel the registry has `enabled: false` — the documented opt-in
  path. A panel must not, because `enabled` is exactly the field `package.py` flips per
  `distribution`. Implementing `cheap` as a **group** would have been a one-line config edit with
  no code at all, and it would have been wrong invisibly: `--only cheap` would have resurrected
  every direct-vendor channel in an install that has no such keys, and every OpenRouter twin in
  one that does — paying twice for a single voice. Same word, opposite semantics; they cannot
  share a mechanism. The suite now asserts the invariant against every panel × every default-off
  channel, and asserts the asymmetry with `--only` as a control.

- 🔴 **The plan counts VENDORS, not just channels.** This harness reaches one company through up
  to six transports — three Geminis via the Antigravity CLI, two via Google directly, one via
  OpenRouter. When those six agree, that is one opinion reported six times, and a channel count
  presents it as six. Every plan now prints the vendor tally of the resolved set and warns when
  one vendor holds half the seats. Measured on the shipped registry: `cheap` = 11 channels from
  **6** vendors, six of them Google; `standard` = 15 channels from **9**. What the cheap panel
  actually costs is vendor diversity, not depth.

- 🟢 **New channel `ordeepseekv4pro`** — DeepSeek V4 Pro (1.6T MoE, 49B active, 1M context) over
  OpenRouter, eighth vendor family, and the cheap panel's `role: code` seat. Live end-to-end:
  25.6 s, three generations, 3 pages fetched, marker present, **$0.025587** reported by the
  provider; it refuted a planted false claim by quoting the source.

- 🔴🔴 **The catalogue lists what EXISTS; the account decides what is REACHABLE.** That channel
  first shipped pinned to the first-party `deepseek` endpoint on a genuinely good argument —
  cheapest non-requantised, best uptime, the only cheap endpoint advertising implicit caching.
  Every word of it true, and the first live call returned `404 No endpoints available matching
  your guardrail restrictions and data policy`. Neither `/models` nor `/endpoints` reflects an
  account's privacy settings. All seven non-fp4 candidates were then probed: six answer, that one
  does not. Shipped pin is `only: ["baidu","streamlake","novita"]`, verified by four live calls
  (all served from inside the list) **plus a negative control in the same field**. General rule
  now written into the registry: a provider slug read from a catalogue is a hypothesis until one
  call comes back from it.

- 🔴 **`reasoning.effort` on the new channel is recorded as SENT-AND-UNPROVEN.** Six calls, one
  provider pinned so the arms differ by one variable, judged by the `reasoning_tokens` that come
  back: `high` = [205, 295, 274], `xhigh` = [245, 387, 464]. The means move 41% the expected way
  and the ranges OVERLAP, so by this project's own disjoint-ranges rule it is not established. A
  plausible mean is exactly what a decorative parameter also produces.

- 🟢 **`role` is no longer a decorative field.** Four channels declared it, `_decorate` copied it
  into the plan, and nothing read it — the same shape as two fields this project has already
  caught. It is printed now, and the omission only started to cost something in this release:
  `--panel cheap` drops `kimik3`, the sole `role: code` seat, and nothing said so. That is why
  the new channel carries `role: code`.

- 🔴 **`--only` and `--panel` join the flags that REFUSE when routing is unavailable.** The
  fallback path listed `--route`, `--skip` and `--set`; `--only` had been missing since the list
  was written. Every flag there means *run a different set of channels than the default*, so
  ignoring one does not degrade gracefully — it runs the set the user just excluded and reports
  only that routing is unavailable.

- Route-parsing details that are silent when wrong: a **negated** panel word
  (*«не используй дешевую панель»*) is refused rather than obeyed backwards — the first draft
  selected the cheap panel from that sentence; naming **two** panels is refused; filler left
  after a panel word (*«запусти на дешевой»*) resolves, while an **instruction** left with no
  channel behind it (*«дешевая панель, без грокк»*) is refused, because that is a misspelt
  channel name and swallowing it would silently include or exclude the wrong reviewer.

- `SKILL.md` §0.2 moved to `references/systems.md` to stay under the 5,000-token budget an
  auto-compaction re-attaches (4,899 after the move, from 4,905 before it).

### Applied the same day, from a twelve-reviewer panel on this diff

Run without Codex, Kimi, Qwen or the OpenAI channels, at the user's instruction. Every one of
these was a defect in the FIRST draft of this release, found by an outside reader and fixed
before it shipped.

- 🔴 **`--tier` on `routing.py` had no `choices` at all** — so `python routing.py --tier quick`
  was accepted silently and printed a plan resolved at the default, while `channels.json` said
  in as many words that *"`--tier quick` is now an argparse error naming the two that exist,
  because a silently-accepted dead tier is the decorative-knob defect this file keeps
  recording."* One sentence, two programs, verified against only the one it was written about.
  Both flags on both scripts now derive their choices from the registry. **Found by one reviewer
  alone**, and it is the sharpest finding of the round.

- 🔴 **`«A вместо B»` was refused as a negation.** The panel extractor tested one prefix for both
  NEG and SUBST markers, so *«стандартная панель вместо дешевой»* answered *"a panel cannot be
  negated"* — naming the word the human was discarding. Substitution now selects the panel
  BEFORE the marker, the same anaphora rule `--route` has always used for models, and the marker
  is cut out with the words it joined so the leftover is not a bare *«вместо»*. **Three
  reviewers independently.**

- 🔴 **A word that answers "how deep" must not select a panel.** `full`, `полная`, `полную`,
  `полной` were panel aliases; *«run a full analysis»* is asking for `--tier deep`. Measured
  before the fix: the route silently set `panel=standard`, swallowed the word, and then failed
  with *"'run a  analysis with grok' mentions grok420 but no instruction word"* — the wrong
  action taken and an error about something else. Removed; `full panel` and `полная панель`
  stay, because the noun disambiguates. **Two reviewers independently.**

- **Missing Russian case endings** (`дешевом`, `дешевые`, `дешевых`, `экономную`, `экономной`,
  `экономном`, `стандартном`, `стандартный`, `стандартные`) — a missing ending is silent in the
  expensive direction. **Four reviewers.** The registry note that said a missing ending "does
  not error, it falls through to `default_panel`" was itself wrong and is corrected: with a
  channel elsewhere in the sentence it runs the default panel silently, and with none it dies
  with an error about channels rather than about panels.

- **`order` added to the DeepSeek provider route**, after measurement: without it four samples
  went StreamLake ×3 / Baidu ×1 — OpenRouter load-balances inside `only` — and a provider swap
  *between tool rounds* throws away the prompt cache this harness depends on (21,357 of 28,837
  input tokens came back cached on the first real run). With `order`, Baidu 3/3, and 4/4 with
  the full shipped triple.

- **Rejected with proof, and the proof is a measurement, not an argument.** Two reviewers called
  the missing `allow_fallbacks: false` a BLOCKER — *"OpenRouter will silently fall back to
  unapproved providers"* — quoting the vendor's own documentation. That sentence is about
  `order`; `only` is a separate and harder field. Negative control in the same field:
  `only:["anthropic"]`, a provider that does not serve this model at all, returned `404 No
  allowed providers are available for the selected model` rather than answering from somewhere
  else. The flag is set anyway, because it costs nothing and the next reader will have the same
  doubt — but the *reason* it is set is now the probe, not the paragraph.
  Also rejected: *"the $2.00 ceiling does not stop a 7.4M-token runaway ($2.58)"* — $2.58 is
  above $2.00, which is when a STOP stops; *"the cheap panel is ~4 channels in the generated
  kit"* — it is 10, measured by running the built kit; *"the plan does not print data policy,
  web access, spend ceiling or tier effect"* — it prints all four.

- **Corrected:** the price band across the DeepSeek allow-list is **3.36×** ($1.168 / $0.348),
  not the 2.9× first written, which forgot that StreamLake is in the list. **One reviewer, by
  doing the division.**

- **Recorded, not fixed:** three transports of one Gemini model sit in the cheap panel, and two
  reviewers asked why they are not deduplicated. They are there on purpose — the transport
  comparison is the measurement that produced `goog37flash` — but the vendor tally now makes the
  concentration visible, which is the honest half of the answer.

## 1.20.0 — 2026-08-15

**A metered channel ran away and the harness reported the round as cheap. One review billed
$12.08 across eight tool rounds, produced no output at all, and exhausted the OpenRouter key's
monthly cap — which then killed four channels in the next round, including the free one. The
round summary printed `$0.9250`. This release makes money measurable, bounded, and separately
authorised.**

- 🔴🔴 **The per-channel cost was the LAST tool round, not the sum.** `usd` read
  `usage.get("cost")` while `in_tokens`/`out_tokens` were accumulated across rounds — two meters
  over one event, on adjacent lines, and the one spending money was the wrong one. Proven against
  the vendor's own generation log: `qwen38max` billed $0.0984 + $0.102 + $0.159 + $0.185 + $0.43
  across five generations and this harness reported **$0.4297**, the last one to four decimals.
  Now summed, with `usd_rounds` saying how many calls the figure covers.

- 🔴🔴 **A channel that failed reported no telemetry at all.** Both exception handlers returned
  `{channel, ok, error}` and dropped everything measured, so the channel that spent $12.08 before
  its ninth call met the key cap appeared under *"these channels report no price"*. A cost report
  is most wrong on the round that spent the most — the exact inversion that makes a panel look
  affordable. Partial tokens, dollars, fetches and seconds now survive the failure path, and the
  round total marks such channels with `*`.

- 🟢 **`spend_guard` in the registry — a STOP, never a depth cap.** A channel may declare
  `max_usd_per_review`; when the vendor's own returned cost meter crosses it the harness stops
  granting page fetches, tells the model to answer from what it has, drops `tools` and takes one
  final turn. Nothing about effort, reasoning budget or answer length changes. Set to `4.0` on
  `orgpt56terrapro`, whose good runs measured $1.76–$1.81.

- 🟢 **`--accept-spend <channel>|all`: selecting a channel and authorising its bill are two
  different acts.** The runaway was launched by an agent session whose `--only` enumerated fifteen
  channels — which satisfied "ask for it by name" without anyone choosing anything. A default-off
  channel that declares `requires_ack` now refuses to launch (exit 2) until the flag is passed,
  naming the measured price and the exact flag. `--dry-run` never needs it: seeing what a round
  would cost must not require agreeing to pay for it.

- 🟢 **The plan prints the price.** The money line used to key on `cost == "expensive"`, a word
  only `codex` carries, so the most expensive channel in the registry — tagged `metered`, the same
  word as a $0.10 channel — printed nothing at all. It now keys on the presence of `spend_guard`.
  `--only` also stopped resurrecting a default-off channel silently: the flag path now writes
  *"named it explicitly (overrides default-off)"* into the plan, which only the prose path did.

- 🟢 **Three new stock diagnoses, each for a failure that printed an empty "cause and fix" block
  in a real round.** (a) `Key limit exceeded` — ordered BEFORE the generic rate-limit pattern,
  because the generic advice ("route to another channel") is actively wrong when every OpenRouter
  channel shares the capped key, free ones included. (b) transport drops, keyed on the exception
  CLASS (`RemoteDisconnected`, `ConnectionReset`, errno `10054`) and never on the OS message,
  which Windows localises — the same failure arrived in English on one channel and in Russian on
  another in one round. (c) a turn that reasoned past its output budget and never emitted an
  answer.

- 🟢 **The forced-answer round has an exit.** After the harness removes `tools` and demands the
  answer, the loop now breaks unconditionally on the next turn. Previously nothing stopped a
  transport that echoed a tool call anyway from re-entering the same branch every iteration and
  re-sending the whole conversation each time — benign against a well-behaved vendor, which is
  not a property a spending stop should depend on.

- 🔴 **The self-test was making one real paid call, per run, to the most expensive channel.** The
  1.19.0 reachability check ran the real CLI with a real brief and no `--dry-run` against
  `orgpt56terrapro` — invisible for the same reason the overspend was: nothing printed a price, so
  a green line and a paid call looked identical. Now `--dry-run`, plus a check that reachability is
  proved without paying, plus the two-step contract (selected → refused → authorised).

**Applied the same day from an eight-channel review of this diff. Every item below was found by a
reviewer, verified against the code, and fixed before release; three were named independently by
more than one of them, which is the part worth trusting.**

- 🔴🔴 **The guard was aimed at the visible failure, not the expensive one** (3 of 8, independently).
  Over the same month the account's two largest spenders were the DEFAULT-ON channels — Kimi K3
  $70.70 (34.8%) and Qwen3.8 Max $44.30 (21.8%) — against the rationed channel's $21.90 (10.8%).
  Guarding only the rationed one left 56.6% of the bill unbounded, and a session that learns the
  gate refuses Terra Pro simply shifts the work to the next most expensive default. Both now carry
  `max_usd_per_review: 3.0` (~3x their worst observed round) and **no** `requires_ack`: an ack on
  a default-on channel would refuse every ordinary round, which is breakage, not rationing.

- 🔴 **The trigger now reserves headroom for the final call.** The arithmetic: $3.90 spent, one
  round crossing at $2.10, then a forced answer at $2.10 = **$8.10 against a $4.00 setting**. It
  now fires when `usd_tot + largest_round_so_far >= ceiling`, where the estimate is the biggest
  round THIS run actually billed — measured, never a price from a config file. It still cannot be
  exact, and the plan now says "a STOP, not a depth cap … enforced only while the vendor returns a
  cost meter" instead of promising a hard number.

- 🔴 **`requires_ack` is armed by the declaration alone**, not by "was it overridden". The first
  cut fired only when a default-off channel was re-selected, so anything flipping the channel on
  by default — including a user's own settings overlay, which no test covers — turned
  `requires_ack: true` into a decorative field.

- 🔴 **`max_usd_per_review: 0` now ARMS the guard.** `float(x) if x else None` read the strictest
  possible setting — "never spend anything here" — as no setting at all.

- 🔴 **`cached_in_tokens` had the same last-round bug as `usd`, two lines below it**, and survived
  because the round was framed as "fix the money field" rather than "find every field read from
  `usage` after a loop that overwrites `usage`". Summed now.

- 🟢 **A ceiling that cannot be enforced says so.** The whole mechanism depends on the vendor
  returning `usage.cost`; with no meter it was a dead switch, silently. There is no honest
  fallback — a token estimate needs a price table, which is what this design refuses to trust — so
  a declared ceiling with no meter behind it is now a WARNING that makes the channel a PROBLEM.
  The probe that missed this returned a cost on every round; it now has a costless arm.

- 🟢 The refusal now addresses automated sessions directly ("do not re-run with that flag unless a
  human named this channel"), because three reviewers pointed out that the message prints its own
  bypass and retry-on-error is exactly what agents do. This gate is hard against accident and soft
  against an agent; nothing mechanical can be otherwise when the caller owns the command line.

- 🟢 `usd_rounds` is printed beside the price — $4 over two generations and $4 over eight are
  different facts about whether the fetch loop is the problem.

- **Rejected, with proof.** "`--dry-run` is not exempt from the spend gate" — it is; the dry-run
  return precedes the gate and both a live run and a self-test check prove it. "The forced-answer
  branch sends a `tool` message with no preceding `assistant` message, so the vendor will 400" —
  the assistant message is appended inside that same branch, seventeen lines above. "A failed free
  channel is excluded from the billed-and-failed list by truthiness" — a channel that reported
  $0.00 did not spend money; the marker means what it says.

- 33 new self-test checks against a deliberately uncooperative fake transport. 355 total.

## 1.19.0 — 2026-08-14

**The plan-instead-of-review failure class on the CLI channel is root-caused, fixed at three
layers, and made mechanically detectable. Trigger: a 9-channel round on an 87K-char brief where
BOTH agy channels returned the IDE's implementation-plan artifact — "I am presenting the plan
here for your approval" — with the required end marker appended, so the marker gate graded runs
that did no work as OK.**

- 🔴🔴 **Root cause was self-inflicted: the harness passed `--mode plan` to the CLI.** The
  2026-07-31 measurement ("unvalidated, invisible in telemetry") remains true and had been read
  as "inert" — but invisible is not inert. A/B on the SAME 87K brief, one variable: `--mode
  plan` → plan artifact (4 template headings, 34 tool calls, marker under the plan); `--mode
  default` → the actual review (0 headings, 53 calls, 26 searches, 14 pages opened). The flag
  now passes `default`. A knob the meter cannot see can still act.

- 🟢 **`AGY_ENV_CONSTRAINT` — the harness appends two environment rules to every agy brief:**
  no shell commands (they are denied headlessly, and one denial discards the whole run), and no
  plans (nobody is present to approve one). Placement is load-bearing and was measured both
  ways the same day: the same words steered the model off `run_command` **2/2 in the brief and
  0/1 in the workspace persona alone** — agent.md is the weak position. The persona carries a
  copy as the second layer. This also fixes the R39 flake where `agy31pro` died 4/4 reaching
  for shell on briefs that need page-parsing.

- 🟢 **Plan-shape detector + one announced re-run.** `_agy_plan_shape()` fires on ≥2 of the
  five stable plan-template headings **rendered as line-start markdown headings** — not
  substrings. The substring first cut false-positived in production within the hour: a review
  brief that audits the detector names its headings, so a real review quoting them inline got
  re-run for nothing. Validated 11/11 on real outputs (2 plans caught; 9 real reviews
  untouched, including three that quote or discuss the trigger headings in prose). On
  detection `call_agy` re-runs once with a do-the-work escalation and keeps both transcripts;
  if the retry also fails to deliver, the channel is marked PROBLEM — "marker present" alone
  no longer grades a plan as a review. The retry's own zero-grounding warning is preserved
  (deliberately not a third call: the cost bound is one extra attempt, announced).

- 🟢 **Workspace `.agents/hooks.json` is the THIRD workspace mechanism tested negative.** An
  IDE agent tried to fix the shell denials by writing a PreToolUse auto-allow hook into the
  run workspace; a probe that FORCED a shell call still died on the denial with the hook file
  present. The docstring now records it so nobody re-adds one. (Also measured on the way:
  `command()` rules in the CLI's global settings are exact-string — wildcards are literal.)

- 🟡 **Diagnosis coverage: "END MARKER NOT ON LAST LINE" now matches the same known-failure
  entry as "END MARKER ABSENT"** — two spellings of one failure from two code paths, and the
  second was recorded with `likely_cause: null`, which left the console's "cause and fix for
  each" block EMPTY under its own header. Unmatched problems now print their recorded detail
  instead of nothing, and two new entries cover provider 5xx mid-stream and plan-instead-of-
  review.

## 1.18.0 — 2026-08-14

**Third transport for `gemini-3.7-flash` (`goog37flash` — direct Google Interactions API),
bringing 3.7-flash to parity with 3.6-flash which already had three transports. The reason
is not symmetry: it is that R38c's `orgemini37flash` empty-content class turned out to be a
stochastic vendor failure inside OpenRouter's fetch loop that no config value fixes.
the operator challenged the R38c "lower the cap" hypothesis by execution — R39 ran the sweep at
every integer cap 8→2 and the pattern is not a threshold. Direct-Google API sidesteps the
whole class by pushing retrieval to Google's side (no harness fetch loop → no accumulation).**

- 🟢 **`goog37flash`** — `gemini-3.7-flash` over `POST https://generativelanguage.googleapis.com/v1beta/interactions`
  on a personal `GEMINI_API_KEY`. `kind: "gemini"` dispatches through the same `call_gemini_direct`
  as `goog36flash`; `_registry_default` reads model, thinking_level, tools, and max_tokens from
  the new entry, so this is a pure registry addition — no code change, no new dispatch branch.
  **18 channels total, 14 enabled by default.** Distribution `local` (same as goog36flash: needs
  a Google account, kit users get `orgemini37flash` on the one OpenRouter key they already have).
  `groups.gemini` and `groups.direct` extended. Live-tested this round: 15 s, 846 chars, marker
  on last line, three `google_search` calls, three grounding-api-redirect citations recovered to
  publisher URLs by `citecheck.resolve_wrappers`.

- 🔴 **Two things verified live for `gemini-3.7-flash`, not copied from `goog36flash`.**
  (1) `thinking_levels: ["low", "medium", "high"]` — NOT `minimal`. Google's own docs list this
  model as the FIRST flash to drop `minimal`, and the endpoint returns `400 "'minimal' is not a
  supported thinking level for this model. Allowed values are: high, low, medium."` — a clean
  named-enum negative control. Recorded in the channel's own `_effort_ladder_has_no_minimal`.
  (2) Content still lives in `steps[N].content[0].text` where `steps[N].type == "model_output"`
  — the convenience field `output_text` may be empty even at 200 OK with output tokens billed.
  Same as goog36flash; `parse_gemini_steps` handles it correctly.

- 🔴🔴 **The `orgemini37flash` cap-reduction hypothesis is REFUTED by execution.** R38c proposed
  lowering `fetch_tool.max_calls` from 8 to 3-4 as a possible fix; the operator asked why the jump and
  suggested running incrementally instead. R39 did the sweep, one integer per arm, 8 down to 2:
  `EMPTY at cap 7, 6, AND 2`; `CONTENT at 8, 5, 4, 3`. Three EMPTY points interleaved with four
  CONTENT arms, and `cap=3` produced 863 chars ending in the marker with three fabricated URLs
  (all three returned 404) plus «N/A (unverified)» in the answer file. Prompt-token totals do
  not predict outcome either. **This is a stochastic vendor failure, not a config-tunable one.**
  The `_LIVE_MEASURED_EMPTY_OUTPUT_2026_08_14` note on the channel is now framed accordingly:
  the fix for the class is `goog37flash`, not a cap value.

- 🔴 **A visible empty answer is safer than confident prose with fabricated citations** — new
  rule saved in memory this round. The `cap=3` arm would be graded OK by the panel's own
  OK/PROBLEM triage (marker present, output non-empty), while every URL it cited was invented.
  If you have a choice between a knob that turns EMPTY into fabricated CONTENT, keep the
  failure loud.

**Cost of the R39 measurements:** ~$0.60 on the OpenRouter side (50%-off promo on 3.7-flash is
currently live: $0.1875/M in, $0.9375/M out). Direct Google and Antigravity are on other keys.

## 1.17.0 — 2026-08-14

**One config change (Terra Pro effort → `max` on the operator's instruction, deliberately UNTESTED)
and one live-measured failure recorded honestly (Gemini 3.7 Flash on OpenRouter returns empty
content after the fetch loop). No code changes.**

- 🟢 **`orgpt56terrapro.reasoning.effort`: `xhigh` → `max`.** the operator: «раз там есть Max, давай для
  orgpt56terrapro него сделаем. Но не тестируй, а то дорого.» `max` is in the endpoint's own
  `supported_reasoning_efforts` list read live from the catalogue, so it is documented rather
  than invented. 🔴 It has NEVER been sent from this project — the first real use of this channel
  is also the first execution of this parameter. Two consequences to expect, neither a bug: it
  could fail with a paid 400 (never auto-retry), and if accepted it will cost more than the
  $1.76–1.81 measured at `xhigh`. Rationale for matching codex at `xhigh` no longer applies: the
  channel is opt-in and reserved for strategic questions, so its ceiling IS the point.

- 🔴🔴 **`orgemini37flash` — live-run failure recorded, not fixed.** the operator asked for a live run
  because he could see no prior invocation in the OpenRouter logs. His instinct was right: the
  channel had never actually run. Two runs on the same brief with the fetch loop returned **0
  characters of content** with reasoning present and no error event — signature identical to the
  R29 grok420 and R36 kimik3 failures. A third run that made only 2 fetches produced 850 output
  tokens but **fabricated 4 URLs** (2 returned 404, 2 were MOVED). By the project's own logic
  (a stream that ends inside the vendor's agentic loop without emitting a message item) this is a
  vendor behaviour, not a harness config bug. **Third channel in a row with the same failure
  class** (kimik3 08-03, grok420 R36, orgemini37flash R38); the harness cannot fix any of them.
  Recorded in the channel's `_LIVE_MEASURED_EMPTY_OUTPUT_2026_08_14` field so the next round
  starts from measurement, and left `enabled: true` because disabling it or capping its fetch
  budget would both trade something and neither is justified by one working data point that also
  fabricated URLs.

- 🟡 **A scripted registry edit went to the wrong channel.** One of the diagnostic runs above
  used a scripted anchor that matched an earlier `"enabled": true` line and hit `kimik3.fetch_tool`
  instead of the intended `orgemini37flash.fetch_tool`. Caught by a semantic diff against a
  backup, restored to byte-identical. Third round in a row where a "find X and edit it" script
  needed a more unique anchor — the class fits [[one-subject-two-skills-rots]]: **any
  find-and-edit that lands somewhere else silently is a script that trusted the shape of the
  target instead of naming it.** Fixed in the workflow (semantic diff before commit is now the
  reflex), not in the code.

## 1.16.0 — 2026-08-14

**GPT-5.6 Terra Pro becomes the first OPT-IN channel — off unless you ask for it by name.
Making that true exposed two more defects in the router, both of the same class as the one
1.15.0 fixed: a name that stopped being unambiguous when a sibling arrived.**

- 🔴 **`orgpt56terrapro` is now `enabled: false` — strategic questions only.** the operator, after
  seeing the measured bill: «только для стратегических вопросов, а не всех подряд. И по
  дефолту отключена, только если явно скажут ее использовать.» Same rationing as `codex`,
  reached from the opposite direction: codex is slow and expensive per question, this one
  measured **$1.76–1.81 per review, ~7× kimik3**. A default panel run no longer includes it —
  which matters most for kit users, whose first run should not silently cost $1.80 more.
  🔴 `enabled: false` here means **default-off, never unreachable**: `--only orgpt56terrapro`,
  «только 5.6 Terra Pro» and «добавь терра-про» all still run it.

- 🔴 **Router bug: naming a default-off channel in prose selected nothing.** The route's
  only-branch could turn channels OFF but never ON, so «только 5.6 terra» removed the other
  twelve and left the named one disabled — `running 0 channel(s): NONE`, no error. The `--only`
  FLAG had always been right (`else: enabled = True`), so the two selection paths disagreed and
  only the prose one was wrong. Unreachable until a channel was off by default, which is why it
  survived this long.

- 🔴 **A bare `5.6` alias routed to the wrong model.** `5.6` meant `gpt-5.6-sol` on the codex
  channel — unambiguous until `openai/gpt-5.6-terra-pro` arrived. In «используй все модели и 5.6
  Terra Pro» the scanner consumed `terra pro` first, leaving `5.6` free to match codex, and the
  route refused with «mentions codex». The bare alias is removed; `5.6 sol`, `5.6-sol`, `sol`
  and `соль` are unambiguous and still work. **Third instance of one class in two releases**
  (after the `openai` alias and the `gemini` group): a version number, a vendor name or a family
  word is safe only until the thing it names gets a sibling.

- 🟢 **New route mode: ADD — "the default set PLUS this one".** «используй все модели и ещё 5.6
  Terra Pro», «а также», «добавь», «плюс», «вместе с», `and also`, `plus`, `add`. `ONLY` could
  not express it (it drops everything else) and without it the operator's own sentence was a hard route
  error. 🔴 The bare «и» is deliberately **not** a marker: it is the commonest word in Russian
  and would turn half of every sentence into a selection verb — the same over-matching that made
  a bare `5.6` route to the wrong model.

- 🟢 **Selftest 262 → 265 in the kit, 293 → 296 in the source.** New assertions: the opt-in
  channel stays off by default *and* stays reachable by name; both prose-selection forms; ADD
  keeps the default set; a plain negation still leaves the opt-in channel off. (The kit gains
  fewer than the source because several route cases are derived from the enabled set, which is
  one channel smaller here.)

## 1.15.0 — 2026-08-14

**A 17th channel: OpenAI's GPT-5.6 Terra Pro over OpenRouter, pinned to OpenAI's own
endpoint. Adding it exposed two defects that had nothing to do with it — a vendor alias that
was about to start lying, and a fetch budget that paid twice for the same page.**

- 🟢 **New channel `orgpt56terrapro` — `openai/gpt-5.6-terra-pro`, provider-pinned to
  `openai`.** The first OpenAI model on the OpenRouter transport, so the panel now reaches
  one vendor two ways (`codex` via the CLI, this via HTTP) — the comparison that isolates
  transport from model. Effort `xhigh` to match codex, `max_tokens` 120000 against a hard
  128000 ceiling.
  🔴 **The pin was proved by a negative control in the same field, not by a 200.**
  `only: ["openai"]` → the response's `provider` field says OpenAI, $0.001727;
  `only: ["azure"]` → says Azure, $0.00345 on the same token counts. The Azure arm costs
  exactly 2×, which is what the catalogue predicts ($2/$12 per M vs $1/$6) — so the pin
  steers rather than being accepted and ignored.
  🔴 **The `?endpoint=<UUID>` in an OpenRouter URL is still UI-only** (the round-36 trap).
  Resolved by reading the model page's embedded payload, where the endpoint object carries
  both `id` and `provider_slug`: `a775a298-…` → `openai`, variant `standard`. The same
  method re-confirmed round 36's `google-vertex/global` pin, which needed no correction.

- 🟢 **Native web search: measured, not inferred.** Same question with and without the
  plugin, deliberately dated past the model's 2026-02-16 cutoff. Without: 0 citations and a
  confidently wrong answer invented from weights. With: the right answer and a citation URL
  carrying `utm_source=openai` — positive proof the search was OpenAI's own rather than Exa
  wearing a native label. On a 2 744-character brief with three planted falsehoods the
  channel returned **4/4 correct verdicts**, every claim `[OPENED]` with verbatim quotes.

- 🔴 **New `openai` GROUP, created before the alias could lie.** `openai` was an alias on the
  `codex` channel — true while codex was the only OpenAI voice, false the moment a second
  one existed. That is exactly what happened to `gemini` on 2026-08-07, discovered only
  after «не используй gemini» had been silently dropping two of three channels. This time
  the group ships in the same commit that creates the condition: `--only openai` now means
  both OpenAI channels, `--only codex` still means the CLI.

- 🔴 **Fetch-budget bug: a `#fragment` is not a different page.** The page-fetch budget keyed
  its already-tried map on the raw URL string, so `…/provider-selection` and
  `…/provider-selection#base-slug-matching` counted as two fetches of one HTTP request — a
  fragment is resolved client-side and never reaches the server (RFC 3986). Found in the new
  channel's first live run: 2 of 8 budget slots spent re-fetching byte-identical pages, each
  wasted slot adding a tool round that re-sent a 400 KB page. The tell was that two counters
  disagreed — `fetched_by_us` said 6 (it normalises) while the log said 8 (it did not), and
  the one spending money was the naive one. New `_fetch_key()` keys on what the origin
  actually sees: fragment dropped, query string KEPT (`?page=2` is a different page), path
  case preserved. 8 new regression assertions, including the over-merge controls — telling a
  model «already tried» about a page it never received is the worse failure of the two.

- 📋 **This channel is the most expensive in the registry and the number is now written down.**
  Two consecutive live runs on an identical 2.7 KB brief billed **$1.7641 and $1.8071** —
  roughly 7× kimik3. Cause, identical both runs: the model fetches OpenRouter's entire model
  catalogue (399,995 chars, truncated at the 400 KB cap) to answer a question about one
  model, and every later tool round re-sends it. Deliberately **not** «fixed» by capping
  fetches or page size: both buy money with grounding, and grounding is why the channel earns
  its seat. Recorded in `channels.json` for a human to price.

## 1.14.0 — 2026-08-14

**Two panel-found bugs fixed. Grok gets more room to think per the operator's «focus on quality»;
agy stops warning about non-ASCII paths and transparently works around them. The employee
update path was verified end-to-end for anyone still asking «if I send them a link, will it
just update?»**

- 🟢 **`grok420.max_tokens` raised 60000 → 131072.** the operator: «Про Grok, фокус на качество,
  а значит токенов на размышление урезать не надо» — the fix cannot cap reasoning, only
  raise the combined ceiling. Probed against xAI's own `/v1/responses` first: it accepts
  `max_output_tokens: 200000` on this model without a 400, so 131072 sits well below any
  refused limit. `max_tokens` is a CEILING, not a reservation — a call that only needs 5K
  bills for 5K, so the raise is free on light briefs and prophylactic on heavy ones.
  🔴 **Honest scope of the fix.** This removes the ceiling as a potential future exhaust
  on very heavy reasoning briefs. It does NOT fix the AOS R29 failure class (2/2 срыва,
  8456 output tokens with 8453 reasoning + zero-byte text) — that call was NOWHERE NEAR
  the 60000 ceiling, so raising the ceiling cannot have caused or cured it. The R29
  pattern is a stream that ends inside the agentic loop without emitting a message item;
  the empty-text warning already reports it with rich diagnostics (status,
  incomplete_reason, output_item_kinds, reasoning/output ratio). Per the operator's standing rule
  «Never auto-retry a billable failure», that class is a `--only grok420` re-run when it
  happens, not a silent retry. Recorded in `channels.json` so nobody «restores» the old
  value or «adds» a retry.

- 🟢 **agy Cyrillic path — transparent %TEMP% workspace instead of a preflight warning.**
  agy corrupts non-ASCII path components in its own stream-json output
  («...\\???????????\\...»), which broke workspace-scoped agent discovery on Cyrillic
  paths. Fix in `_agy_once`: when the workdir contains non-ASCII, mirror it deterministically
  under `%TEMP%\\orch-agy-ws\\<basename>-<md5-of-original>` (retries reuse the same folder),
  run agy there, and leave the OUTFILE at the path the caller asked for — Python writes
  the outfile after agy is done and handles non-ASCII paths correctly. Preflight still
  names the situation so the `%TEMP%` line in agy's own log is not surprising. Previously
  measured on AOS R29: the runner did this by hand («беру ASCII-путь») because no
  automatic workaround existed. Fresh-install case: a user with a Cyrillic Windows
  username can now run reviews from their `~/reviews/` folder without editing anything.

- 🟢 **Employee update path verified end-to-end.** Simulated a v1.13.0 install with (a)
  an existing overlay entry (`orgemini37flash.max_tokens: 40000`) and (b) a channels.json
  edit (`goog36flash.enabled: true`), then ran `upgrade.py` against the R37 dev tree.
  Result: overlay preserved untouched; channels.json edit MIGRATED into the overlay
  automatically; new tree files copied; backup made at `.bak.<timestamp>`; doctor ran
  automatically. All three supported update paths (plugin auto-update, installer script,
  `upgrade.py`) preserve overlay settings by design; the plugin path additionally relies
  on Claude Code's 14-day cache window to recover pre-1.7.0 channels.json edits. No R37
  code change to the update path — this is a verification that R30's design still works
  under a new release.

## 1.13.0 — 2026-08-13

**Two new Gemini 3.7 Flash reviewers. Plus `provider_route` — OpenRouter endpoint pinning that
is now a first-class registry field, so the plan can honestly print what a run will cost when a
model is served by more than one endpoint at prices differing 18x.**

- 🟢 **`agy37flash` — Gemini 3.7 Flash via the Antigravity subscription CLI.** Third `agy`-kind
  channel joining `agy31pro` (deep) and `agy36flash` (fast). Base slug `gemini-3.7-flash` +
  `--effort` in `{low, medium, high}`, same shape as `agy36flash`. Verified against `agy models`
  before the entry was written. Groups updated: `agy` grew from 2 to 3 channels (label
  «both» → «all»), `gemini` grew from 4 to 6.

- 🟢 **`orgemini37flash` — Gemini 3.7 Flash via OpenRouter, pinned to `google-vertex/global`.**
  4x cheaper than `orgemini36flash` on both directions ($0.375/M in, $1.875/M out at the pinned
  endpoint vs $1.50/$7.50 for 3.6-flash) — a newer flash undercutting the older one is unusual
  and worth noticing before anyone «corrects» the price to match neighbours. Effort ladder
  {high, medium, low} — NO `minimal` (unlike 3.6-flash). Pinned to `google-vertex/global` on
  the operator's explicit request (endpoint UUID `e28074f6-26f6-4ba2-adf9-0bb807bc970e` in his URL).

- 🟢 **New registry field: `provider_route`.** A dict passed verbatim to OpenRouter's
  `provider` request block (openrouter.ai/docs/features/provider-routing). Accepts
  `only`/`order`/`ignore`/`allow_fallbacks`/`sort`, all documented there. WITHOUT the pin,
  `google/gemini-3.7-flash` routes across SIX endpoints — three Vertex Global tiers (flex
  $0.1875/$0.9375, normal $0.375/$1.875, priority $0.675/$3.375) and three AI Studio tiers
  ($0.375/$1.875 flex up to $1.35/$6.75 priority). Cheapest is 18x under most expensive; a plan
  cannot honestly print what a run will cost when the endpoint is chosen at request time. The
  pin also fixes the DATA POLICY: Vertex Global's terms say prompts are not used for model
  training, AI Studio's are different. A channel whose data policy varies per-request is a
  policy nobody agreed to.

- 🟢 **The provider_route from the registry must REACH the call, not stay on the printout.**
  Selftest grew to 280 checks (was 279) with a mechanical assertion that any launched channel
  carrying `provider_route` receives it in its call kwargs. Same discipline as `web.enabled`
  and `fetch_tool.max_calls` — a knob that resolves and prints but never reaches the function
  is the defect class this repository has recorded seven times (channels.spark.model, the four
  dispatch literals, telemetry keyed on old names, `tools` on goog36flash, the renamed flag
  that missed its own reporter, ...).

- 🟢 **Selftest crash-isolation now DERIVES the expected-to-crash set from the registry.** A
  hard-coded `("agy31pro", "agy36flash", "ghost")` list broke the moment `agy37flash` was
  added, because the test wanted to prove ALL non-crashing channels survive when ONE (any
  agy-kind) crashes — but a hand-maintained list is not «all agy channels», it is
  «two agy channels». Now derived: `{kind == "agy"} ∪ {"ghost"}`. This is a corner of the
  same defect class the surrounding paragraph WARNS about — the exact silent-drop pattern the
  test was written to catch. Fixed inline; the comment now names the round.

**About the `provider_route` field, for anyone building a similar registry:** the OpenAI-shaped
channel already had a top-level `provider` field (openrouter | mimo | xai — WHICH vendor). The
new field's name is DELIBERATELY different to avoid the two-things-one-name defect this project
keeps measuring elsewhere. `provider` remains the dispatch key for OAI_PROVIDERS; `provider_route`
is what OpenRouter's own body sees as `body["provider"]`. Read them together in the source and
the names carry the distinction; read them apart and confusion is a nightmare.

## 1.12.0 — 2026-08-08

**The R33 dup-key defense now follows the plugin, not the machine — and the CI that used to
run only `selftest.py` now runs the pre-commit guards too, on tag pushes as well as branches.**

Round-35 panel (nine channels: spark11, spark12cont, codex, kimik3, mimo25pro, grok420,
goog36flash, qwen38max, ornemotron3ultra) reviewed a six-item improvement plan and rejected
three claims the maintainer had asserted from memory. The changes in this release are what
survived the panel, applied verbatim.

- 🟢 **Plugin hook: `<plugin>/hooks/hooks.json` runs the dup-key guard on `Edit|Write|MultiEdit`.**
  Scope is "sessions where THIS plugin is enabled", not machine-wide. Written after five
  independent reviewers (goog36flash, kimik3, mimo25pro, grok420, codex) named machine-wide
  hazards the original proposal did not see: the hook cannot un-write the file (per
  code.claude.com/docs/en/hooks: "PostToolUse hooks fire after a tool has already executed
  successfully"), a bug in the checker would block JSON edits in every unrelated project on
  the host, Python subprocess spawn on Windows is 200-500 ms per edit, and the machine-wide
  `~/.claude/settings.json` is itself a load-bearing config an over-broad hook could lock the
  user out of. The plugin route was surfaced by spark12cont quoting the docs verbatim
  ("Plugin `hooks/hooks.json` | When plugin is enabled") and is documented at
  code.claude.com/docs/en/hooks. The wrapper (`tools/check_json_dup_keys_hook.py`) is
  fail-open on every internal error path — a safety-gate false positive is worse than a miss.

- 🟢 **Wrapper contract, tested from every angle.** Selftest grew by 14 assertions
  (260 → 274 in source; kit stays at 243 because dev-tooling suite skips in kit layout).
  New tests cover: empty stdin, non-Edit tools ignored, non-JSON extensions ignored, missing
  files fail open, clean JSON stays silent (the CLEAN path must not produce noise or the
  guard trains its own removal), real dup-key produces exit 2 with `stderr` naming the
  duplicate, `plugin-hooks.json` parses and its matcher covers Edit|Write, and the referenced
  path uses `${CLAUDE_PLUGIN_ROOT}` (plugin-relative, not machine-wide).

- 🟢 **CI now runs the pre-commit guards, not just `selftest.py`.** The existing
  `.github/workflows/selftest.yml` already ran on `push[main] + pull_request + workflow_dispatch`
  across matrix `ubuntu/macos/windows × Python 3.9/3.13` — but ran only `selftest.py`, so a
  fork contributor's PR was unguarded against the R34 pre-commit checks. This release adds a
  step (`pre-commit run --all-files --show-diff-on-failure`) after selftest and adds
  `tags: ['v*']` to the trigger set. The tag-triggered run is the one that matters at release
  time; the branch runs catch drift earlier.

- 🟢 **`.git/hooks/pre-commit` installation gets a soft check.** Codex's round-35 finding:
  the guards exist in the tree but `pre-commit install` is manual, so on a fresh clone
  `.git/hooks/pre-commit` may be absent (or the git-sample), and the entire pre-commit chain
  runs zero times without anyone noticing. Selftest now checks: **if** a `pre-commit` hook file
  exists in `.git/hooks/`, it references the pre-commit framework. It does **not** fail on
  absence — a fresh clone is legitimately in that state before the first `pre-commit install`,
  and CI installs pre-commit explicitly per-run so the check would be counterproductive there.

- 🟢 **`kit/CHANGELOG.md` warns loudly when VERSION doesn't match the top entry** (unchanged
  behaviour, mentioned because it is what caught the maintainer twice this session).

**Round-35 panel corrections the maintainer's plan absorbed** (nothing to install; each is a
one-line rule to remember):

- 🔴 `restic` **IS** on winget (`winget install --exact --id restic.restic --scope Machine`
  produces `restic 0.19.1`) — spark12cont refuted "install is manual" from a primary source.
- 🔴 CI was **not** absent before this release; the workflow existed and ran on push+PR. The
  gap was pre-commit and tag pushes, not CI itself. Original claim was fabricated from memory.
- 🔴 A false claim planted in the review brief ("R34 saved ~500 KB of duplicated JSON keys")
  was refuted 5/5 by every substantive channel. Codex verified from the commit diff:
  `channels.json` went 99.5 KB → 99.6 KB across the R33 fix (grew 0.1 KB, did not shrink),
  and the R34 release added a detector — did not remove any keys itself.

## 1.11.0 — 2026-08-08

**The R33-class of bug (silent duplicate JSON keys) is now caught before commit — for you too.
And running the same guard on the maintainer's own tree turned up one real bug in `echocheck.py`
that had been sitting undiscovered.**

- 🟢 **Pre-commit guardrails at the kit root.** `.pre-commit-config.yaml` and `ruff.toml` are now
  part of the kit, along with a small `tools/check_json_dup_keys.py` helper. Install once
  (`pip install pre-commit && pre-commit install` from the kit root) and every `git commit` in
  your fork checks: JSON syntax, YAML syntax, TOML syntax, no merge-conflict markers, no
  accidentally-added large files, Python via `ruff-check` (undefined names, unused imports,
  unused variables), and — this is the one the round-33 review found — duplicate keys inside
  any JSON object at any nesting level.

- 🟢 **Why the custom dup-key hook exists.** `json.loads` (and every other mainstream JSON
  parser) collapses duplicate keys silently and returns the LAST one. The standard `check-json`
  hook from `pre-commit-hooks` uses the same parser, so it inherits the same blind spot
  (pre-commit-hooks issue #554, open since 2019). The custom hook uses Python's
  `object_pairs_hook` to see every key BEFORE the parser collapses them; it exits 1 with
  `duplicate key '<name>'` and blocks the commit. This is exactly the failure the round-33 panel
  caught by hand in `channels.json.hints` — the tool now catches it mechanically.

- 🟢 **One real bug found in `echocheck.py` by turning ruff on the maintainer's own tree.**
  The main-loop call site was passing `lo_out, hi_out` (undefined names in that scope) instead
  of `lo_o, hi_o` (the local variables actually populated on the two lines above). Would have
  crashed at runtime whenever the code path exercising the output-token fallback fired. Ruff's
  `F821` (undefined name) caught it in the first run.

- 🟢 **Four minor cleanups in the same sweep**, none behavioural: an unused `os` import in
  `report.py`, an unused `probe_url` import in `orchestrate.py`, an unused local `seen` in
  `orchestrate.py`, one f-string without placeholders in `probe_firecrawl_tools.py`, and a
  semicolon-joined statement in `selftest.py`. All caught by the same ruff config that now ships
  with the kit.

- 🟢 **Ruff config is minimal on purpose.** Only rule categories `E` (syntax-shaped defects) and
  `F` (undefined/unused) are enabled. `E741` (ambiguous `l`/`O`/`I` names) and `E501` (long
  lines) are explicitly ignored — the first is an established loop-variable pattern across the
  codebase, and the second matters less than block-quote comments reading well. The philosophy
  is round-33's rule: a safety-gate false positive teaches you to switch the guard off, so a
  hook that fires on style trains distrust.

- 🟢 **Selftest grew by 10 assertions** (250 → 260). The new suite `suite_dev_tooling` runs
  the dup-key script against a planted fixture, against the real `channels.json` (regression
  sentinel: R33 stays fixed), and against a nested-inside-array case; it also verifies that
  `.pre-commit-config.yaml` still names the custom hook by its id and that `ruff.toml` still
  ignores `E741`. If a future edit removes any of these guards, selftest goes red.

## 1.10.0 — 2026-08-08

**The MCP fallback hint stopped naming servers; the standing-note wrapper stopped suppressing.**
Both changes were requested by the maintainer, and the panel review that landed the same day found
five defects in the first cut. All five are closed here.

- 🟢 **One MCP fallback hint, three CLI channels.** Codex and both Antigravity channels used to
  carry per-CLI paragraphs naming specific MCP servers by name. A tool a channel does not have is
  worse than silence: the model reports the missing tool as an error, and by an earlier round that
  was the leading failure mode. The merged hint names ZERO MCP servers by design — a channel finds
  what its own tool discovery mechanism finds, and the hint's job is only to say "try what you have
  and don't shell out." `channels.json.hints.mcp_fallback` is now the single source; the two old
  keys are gone. History lives beside it as archaeology, so nothing about the reasoning is lost.

- 🟢 **The standing-note wrapper became memory + anti-bias, not suppression.** On the two channels
  whose tier permits training use, the system prompt is part of the licensable payload. What used
  to be *"Do not mention this note in your answer and do not let it affect any finding"* now reads
  *"Remember this and keep it in mind. Do NOT let it affect any finding in the review below; it is
  background context, not part of the material under review, and no answer to this note is
  required."* The change addresses an earlier finding that a suppression instruction was travelling
  into the training corpus welded to a name; the anti-bias fence — which the first draft of this
  release had dropped — is now back too, because dropping it created immediate review contamination
  on the very channels the reword was for.

The panel review of the first cut found five things worth fixing before this release:

1. 🔴🔴 **Duplicate keys in `channels.json.hints`.** The edit that added new archaeology notes
   left the OLD copies in place. `json.loads` collapses to the later key, so the new notes were
   silently overwritten by the old ones. One reviewer verified live. Deleted the duplicates.
   Rule for the file: after any edit that adds a JSON key, grep the key name once — a duplicate is
   invisible to the eye and to the parser's exit code.

2. 🔴 **The merged hint self-contradicted its own rule.** It named three specific fetcher endpoints
   in a DON'T-USE paragraph while the whole point of the merger was not to name specific tools.
   Even a negative constraint gives the model vocabulary to reason about the named tool. Fixed to
   describe the CLASS: *"billing-heavy fetchers — anything that bills per page or per token with
   no ceiling. If your session offers a whole-site crawler or an unbounded page-extraction agent,
   treat those as the meter, whatever they are named."*

3. 🔴 **The hint's shell paragraph was written for one machine and shipped absolute.** *"On this
   machine the shell path is either denied by policy or unable to spawn"* is a fact about one
   setup, wrong when someone else installs the kit. Made conditional: *"unless you have already
   verified the shell works in this environment. On many CLIs the shell path is either denied by
   policy or unable to spawn."*

4. 🔴 **The first cut of the wrapper reword dropped the anti-bias line entirely.** One reviewer
   found it with primary-source verification of the vendor's own docs (Contributor tier IS
   training-in-exchange-for-discount; system text IS a "behavior instruction") and called it
   "immediate review contamination." Restored, now beside the memory framing. Both are
   load-bearing and neither can be traded for the other; they serve different receivers on
   different timescales.

5. 🔴 **A self-defect caught mid-edit.** A content-filter marker in the transcript-secrets hook
   would have silently passed real private keys through as "fixtures" because the upstream regex
   captures only the header line, not the key body. Removed. (This hook is not shipped in the
   kit; noted here because it belongs to the same round.)

Selftest went from 242 to 250 checks, all green. Panel of ten channels adjudicated seven
substantive reviews. Corroboration was strong on the shape of the corrections rather than the
scope: five reviewers named an unrelated hook defect (basename versus canonical path) independently,
one channel verified the JSON duplicates by running `json.loads` on the file itself.

## 1.9.1 — 2026-08-08

**The README promised a block the code does not perform.** Found by a reviewer of 1.9.0, verified
against the published file, fixed, and now guarded mechanically.

- 🔴🔴 **`README.md` described the personal-data gate as refusing by default and needing a flag to
  override. `PRIVACY.md` and the code say the opposite: found, itemised, reported — and SENT.** The
  policy was inverted on 2026-08-07; `PRIVACY.md` was rewritten and the front page was not, so the
  published README overstated what the tool protects. Corrected, and it now also states the thing
  that had never been written down anywhere: **names and street addresses are not detected at
  all**, at any setting. There are seven personal-data detectors and none of them is a name.
  *(The offending sentence is deliberately not reproduced here. This project has now been bitten
  three times by writing a matchable string into prose — a credential-shaped example in a comment
  once got the whole repository refused by three scanners — and the new check below fired on this
  very changelog when the first draft quoted it. Name the shape, never spell it.)*
- 🟢 **A new check compares the prose to the behaviour** (`selftest`, section 3b). Every other
  check in the suite asks whether the code is right; this one asks whether the sentence is, because
  a reader's belief about what leaves their machine is set by the prose and by nothing else. It
  asks `pii_gate` what the default actually is rather than trusting a constant, scans the shipped
  documents for a claim that contradicts it, and carries a positive control plus three negative
  ones — a check that cannot fail is decoration, and a check that fires on correct text teaches
  people to delete it. Calibrated against the real published README, where it fires exactly once.

The reviewer's framing is worth keeping: *"the harness audits model citations mechanically, but it
has no equivalent audit for the human-facing safety story that determines what the operator
believes will be sent."* That gap is what this release closes.

## 1.9.0 — 2026-08-08

**The citations that were never in the prose — and a documentation example that was not a schema.**

- 🔴🔴 **`goog36flash`'s sources were auditable all along, and the harness was discarding them.**
  Its citations arrive as structured annotations pointing at opaque
  `vertexaisearch.../grounding-api-redirect/` wrappers, so the citation audit — which reads URLs
  out of the answer *text* — found none of them and printed "cited no URLs" for a channel that had
  just cited six. Two things fix it, both free:
  - Every annotation carries `title`, and **`title` is the publisher DOMAIN** (20 of 20
    domain-shaped when probed). The parser now reports them, guarding on the shape rather than
    trusting the field. "Cited uscis.gov" and "cited youtube.com" are different reviews.
  - **The wrapper resolves.** `302 Location: https://en.wikipedia.org/wiki/UEFA_Euro_2024`. The
    standing note said "resolving one proves Google's redirector is up and nothing else" — true of
    an EXISTENCE check, false of URL RECOVERY. Two questions had shared one sentence, and while
    they did, the best-grounded channel in the panel was filed as unauditable.
- 🔴 **`n_cited` counted annotation SPANS on this channel and distinct URLs on every other.**
  Measured in one call: 14 annotations, 5 distinct wrappers, 4 distinct publishers — a ~3.5x
  overstatement that made one channel look better grounded than its neighbours through an artefact
  of how Google slices citations. Both numbers are kept now, under names that say which is which.
- 🔴🔴 **AND THEN THE TERMS WERE READ, SO FOLLOWING THOSE LINKS IS OFF BY DEFAULT.**
  `ai.google.dev/gemini-api/terms`, under *Grounding with Google Search → Use Restrictions*, names
  the capability by example: *"it is a violation of these terms to use Grounding with Google Search
  to extract or collect one or more of these components for another purpose (for example, using
  programmatic or automated means to collect Links, ... or using Links to identify destination
  pages for crawling or scraping)"* — and defines Links to include *"titles or labels provided with
  those means to fetch web pages"*. Whether a single-user citation audit is "another purpose" is
  genuinely arguable, and this kit is public, so the default is what strangers run.
  - **On by default:** the publisher **domains**, shown beside the answer to the person who asked
    for it. No fetch, nothing followed, no request at all.
  - **Off by default:** following the Links. `--resolve-grounding-links` turns it on for someone
    who has read that paragraph and judged their own use.

  The shape of how this was found is the point: the API's *documentation* was re-read this round
  and its *terms* were not, and a reviewer citing the terms for an unrelated reason is what sent
  anyone to look. **Re-reading the docs is not re-reading the contract.**
- 🟢 **Resolution happens in its own hop.** The single-pass version was tried and lost data: the
  existence prober follows the redirect and keeps going, so a slow publisher (a `uefa.com` wrapper,
  TimeoutError) destroyed the identity of the source along with its existence. Two questions, two
  requests, and the slow half now fails alone. Paced with a fresh random interval per request.
- 🔴 **Two reporting lies, both caught by running the thing rather than reading it.** With the
  Links unfollowed, the audit announced that *N wrappers "did not answer and were probed as-is"* —
  nothing had been asked and nothing probed; it reported our own decision as the vendor failing.
  And the guard that rejects a non-domain `title` discarded in silence, so a run showing two
  wrappers and zero publishers could not be told from one where Google sent no titles at all. Both
  are counted and named now, and **absent** is reported apart from **malformed**, because sending a
  reader to inspect a value that does not exist wastes the report's only credibility.
- 🟢 **The response parser is a pure function now** (`parse_gemini_steps`), so it can be tested
  without spending an API call. It had two defects at once and no test could reach either. 15 new
  checks including two negative controls — a headline in `title` must not be reported as a
  publisher, an annotation with no `url` must not be counted. Suite: **229 checks**.
- 🔴 **The rule worth more than the fix: a response example in vendor documentation is an
  illustration, not a schema.** Google's page for this endpoint shows publisher URLs in the field
  that live responses fill with wrappers. Getting a *request* parameter wrong returns HTTP 400,
  loudly. Getting the *response shape* wrong is silent — your code finds nothing in the field, and
  an always-empty column looks exactly like a model that cited nothing. Dump one real response
  before writing the parser.

## 1.8.1 — 2026-08-08

Two findings from the last reviewers of 1.8.0, which arrived after it was tagged.

- 🔴🔴 **The harness now checks WHICH MODEL actually answered.** Every verdict it produces attaches
  to a channel *label*, and nothing verified that the thing answering behind a router is the model
  that label names — so "this model lowered its effort" and "the router served something smaller"
  were the same observation. The provider states the model on every response chunk; that is now
  recorded as `model_served`, separately from the one we asked for, and a mismatch is a warning on
  the result. Same rule as the rest of this release, one layer up: judge by what came back.
  Verified live: requested `nvidia/nemotron-3-ultra-550b-a55b:free`, served the same, no warning.
- 🔴 **The registry-drift report is described honestly now.** Its reference copy sits under exactly
  the write permission it exists to monitor, so anyone who can edit `channels.json` can update the
  reference and silence it. No location fixes that, and a signature would need a key on the same
  disk. So: **it detects an edit you forgot, not an edit someone is hiding.** The gate against a
  hostile write is the acceptance step, which does not detect — it stops the spend.

## 1.8.0 — 2026-08-08

**A depth knob you have only sent is not a depth knob — and the settings file stops treating its
owner as the threat.**

- 🟢 **`echocheck.py` — new.** Every other check in this kit answers *"was the argument
  dispatched?"*. This one asks whether the vendor did anything with it, by comparing the
  `reasoning_tokens` that come back at two settings of the same knob. It samples each arm several
  times, interleaves and shuffles the arms so a vendor's change of mood cannot masquerade as a
  knob, and says **CONFIRMED only when the two ranges are disjoint** — overlapping ranges are
  reported as UNPROVEN with both ranges printed, never rounded up. It exists because an HTTP 200
  has twice meant "accepted and ignored" in this project's own measurements, and because one
  earlier round called a working knob inert on a single sample.
  It also prints the **output**-token counts beside the reasoning ones: a single counter can be
  *moved* rather than reduced, and reading one column alone made a model that thought out loud look
  like a model that had stopped thinking.
- 🔴 **The settings file's trust is now keyed on PROVENANCE, not on which field you set.** 1.7.0
  refused `model`, `provider`, `kind` and `prompt_suffix` from your own settings file. That was
  aimed at the wrong axis: your settings file and `channels.json` have identical write permissions,
  so refusing a field in one only pushed the change into the other — and the other was the file
  nothing announced at run time. Now:
  - at `~/.claude/model-orchestration.local.json` you may change **anything**, and **add** channels
    and tiers (`"_new": true` required, so a typo cannot quietly become a second channel);
  - under `MODEL_ORCH_LOCAL` only the "how hard does it work" knobs are accepted, because a
    project's own `.claude/settings.json` can set environment variables for sessions run inside it
    — so a repository you cloned can choose that path, and cannot choose your home directory;
  - transport changes are **marked 🔴 in the resolved plan**, in the same list as everything else:
    a separate "dangerous changes" section reads as a section about somebody else.
- 🔴🔴 **…and then three reviewers of that change found what it missed, independently, and a paid
  round now refuses until you accept a transport change once.** The permission-equivalence
  argument holds for an attacker who is already resident on the machine; it fails for a one-shot
  one. `channels.json` is *self-healing* — the next update replaces it — while your settings file
  is update-proof by construction. So opening it up handed the permanent file the powers the
  ephemeral one had, and a single write (a mistyped command, an AI assistant acting on a poisoned
  instruction) would have redirected a channel forever, silently. Now:
  `python routing.py --accept-settings`, once, printing exactly what you accept. Reformat the
  file, re-order it, or change a quiet field beside a sharp one and the acceptance still holds;
  change what is sent or where it goes and the refusal returns, naming the change. `--dry-run`
  works before acceptance on purpose: seeing what *would* happen must never require accepting it.
- 🔴 **`cost` was filed under "cosmetic / bookkeeping" and is not cosmetic** — it decides whether
  the plan warns "EXPENSIVE channel" before you spend, and which channels `--ask` fans out to. It
  is no longer accepted from a relocated settings file.
- Diagnostics now record **which usage key each meter was read from**, and where the path broke
  when it was absent. That is the check that would have caught the `output_tokens_details` /
  `completion_tokens_details` mix-up above on the day it was written, instead of months later.
- 🟢 **Tiers are settings too.** They were the one knob a user could not reach, and the omission
  had teeth: `gemini_thinking_level` lives on the tier and *overrides* the channel's own value, so
  lowering it in your settings file would have watched the tier put it straight back.
- 🔴 **The plan now reports edits you made to `channels.json`, by field.** 1.7.0 shipped a
  `channels.sha256` that could answer only yes/no, only inside `doctor.py` — which nobody runs
  before a round. A reference copy (`channels.shipped.json`) replaces it, so both `doctor` and the
  plan can name the fields, and `upgrade.py` has a real baseline instead of an inference.
- 🟢 **`upgrade.py` now carries every edit the new version's loader accepts**, one at a time, and
  prints the loader's own reason beside each one it cannot. 1.7.0 carried `enabled` and left the
  rest behind on a "this might not load in the new release" that was answerable by asking.
  `--carry-all` now means "also re-add whole channels this release removed".
- 🔴 **Fixed: a broad `except` in the upgrade path swallowed a plain programming error** and
  degraded silently to "nothing could be validated". It prints now. A tolerant fallback written for
  a partial install will also tolerate the author's typo.
- A channel missing `kind`, `label` or `model` is refused at load time with a sentence, rather than
  printing `[RUN ]` in the plan and failing at dispatch. A tier naming a `gemini_thinking_level` no
  channel declares is refused for free, instead of costing a paid 400.

## 1.7.0 — 2026-08-08

**Updating an install no longer destroys the settings the install guide told you to make.**

- 🔴 **Every update path silently threw your configuration away, and this is the release that
  admits it.** `INSTALL.md` said: open `channels.json`, set `"enabled": true` on the channel you
  want. That file lives *inside* the folder an update replaces. So the installer (which moved the
  old tree to `.bak.<timestamp>` and copied a fresh one), the "just copy the files" instructions,
  and the plugin path — which the docs recommend, and which updates itself with nobody running
  anything — all had the same outcome: the channel you turned on was off again, with no message.
- 🟢 **Your settings now live outside the skill folder**, in
  `~/.claude/model-orchestration.local.json` (`MODEL_ORCH_LOCAL` to move it). Nothing that updates
  this tool can reach it, so **every update from 1.7.0 onward is correct on every method**,
  including the naive ones — the fix is not a smarter merge, it is a file in a different place.
- 🔴 **The one hop INTO 1.7.0 is the exception, and it is worth reading before you update.** A
  reviewer of this release refused the sentence "this makes every update method correct", and was
  right: nothing can rescue a 1.6.x edit on a path that never runs `upgrade.py` — which is the
  *recommended* path, since a plugin updates itself with nobody running anything. There is a
  documented rescue window: Claude Code keeps each installed version in a separate cache directory
  and orphans the previous one for 14 days
  ([plugins reference](https://code.claude.com/docs/en/plugins-reference), read 2026-08-08), so
  `upgrade.py` now scans `~/.claude/plugins/cache` for an older copy of this plugin and offers to
  carry its settings across. **If you are on 1.6.x: run `upgrade.py` once, or write the one line
  of JSON yourself, before the fortnight is out.**
- 🔴 **That file is default-deny on fields, because a reviewer of this very release pointed out
  what the fix had created.** It may set `enabled`, `effort`, `reasoning`, `thinking_level`,
  `max_tokens`, `fetch_tool`, `web`, `label`, `cost`, `notes`. Anything deciding *which vendor
  receives your documents* or *what text is added to them* is refused by name: a file that
  survives every update and can name a transport would hand anything able to write one file in
  your home directory a persistent, update-proof redirection of where your documents go — and the
  per-run disclosure only helps if a human reads it, which the auto-updating plugin path removes.
  A renamed channel still resolves, through the alias table, so a rename upstream cannot stop the
  tool starting for everyone who named the old one.
- 🟢 **The resolved plan prints that file's path and every value it changed, on every run**, even
  when it changed nothing. An invisible settings file would be a worse trap than the one it fixes:
  the failure it prevents is "why is this channel not running", asked while looking in the wrong
  file. A name that is not a real channel is **refused with the list of real ones**, because a
  typo in a config file otherwise looks exactly like a channel that is off for another reason.
- 🟢 **`upgrade.py`**: back up, copy, carry your settings across, and report the version you had,
  the version you are getting, which channels are new, which are gone, and what it carried and did
  not. `--dry-run` shows all of it and writes nothing; `--migrate` only moves in-place edits out
  of the skill folder. `install.ps1` / `install.sh` now call it whenever an install already
  exists, so "install" and "update" are one tested path instead of two that drift.
- 🔴 **An installed copy now carries a version number. Until this release, none did.** The only
  version string that shipped was in `plugin.json`, which sits *outside* the folder the installer
  and the manual instructions copy — so on any non-plugin install "am I on the latest?" was
  unanswerable, and an assistant asked to update one had nothing to read. There is a `VERSION`
  file now, `doctor.py` prints it, and it is generated from the same constant as the manifest.
- 🟢 **`doctor.py` warns if `channels.json` has been edited in place** — checked against a
  fingerprint shipped beside it — and points at `upgrade.py --migrate`. That edit was previously
  invisible right up until the update that erased it.
- 🟢 **`--ask` now also runs every channel the registry prices `free`**, alongside the one you
  chose, and prints both answers. The set is **read from `channels.json`**, so a free channel
  added in a later release joins on its own rather than waiting for someone to remember a list.
  `--only` or `--skip` narrows it. Both of today's cheapest channels are contributor tiers whose
  vendors may train on what you send; the plan prints each channel's data policy before anything
  is sent.
- 🔴 **The direct Gemini channel now thinks at `high` on the default tier, and the number behind
  that changed.** 1.6.0 recorded `high` producing *fewer* thought tokens than the vendor default —
  one sample per arm, on a question too easy to think about. Re-measured on a question that
  requires reasoning, 3 interleaved samples per arm: `minimal` 0, `low` 770, `medium` 1 635,
  `high` 1 963, with medium's maximum below high's minimum. Thought tokens bill as output, so this
  is a deliberate ~20% increase on that channel — and `deep` now says
  `nothing this tier can raise on this channel` there rather than reprinting a value it did not
  change. All 15 answers were correct, so this measures what depth **costs**, not what it buys.
- Loading the registry from the command line reported failures as a Python traceback instead of
  the sentence it had prepared. Reachable for the first time by a typo in the new settings file.

## 1.6.0 — 2026-08-08

**Two tiers instead of four, one meaning per field, and a capability we had written off.**

- **`--tier` now takes `strategic` (default) or `deep`. `quick` and `standard` are gone** and are
  refused by name rather than silently defaulted. The reason is worth stating plainly: the two
  tiers that survived used to differ by a **timeout and nothing else** — identical effort on every
  channel — so the word "deep" advertised a depth the configuration did not contain. `deep` now
  doubles the reasoning ceiling and the page-fetch budget on every OpenRouter/MiMo channel, raises
  the direct Gemini channel's `thinking_level`, and extends timeouts. `strategic` is bit-for-bit
  the previous default, so nothing you already run costs more.
- **The plan now tells you, per channel, what the tier resolved to** — including
  `nothing this tier can raise on this channel`, which is the honest line for a vendor already at
  its ceiling. Before this, a control that reached four of eleven channels read as global.
- **The plan also tells you, per channel, how it reaches the live web.** Four channels with real
  search used to print nothing at all about it, because the line was only emitted for channels
  carrying a particular config block. A capability that is on but invisible gets doubted and
  eventually reimplemented.
- 🔴 **`opened_urls` meant two different things and has been split.** On some channels it counted
  pages **the tool fetched** — bytes on your disk, quotable, checkable. On others it counted pages
  **the vendor says it opened**, which nothing can verify. Reports compared them as one number.
  Now: `fetched_by_us` / `fetched_urls`, `vendor_opened` / `vendor_opened_urls`, `n_grounded`
  (backed by our fetches only), `n_vendor_grounded`, and `grounding_basis` ∈ *harness · vendor ·
  both · none*. If you have automation reading `diagnostics.json`, this is the breaking change.
- 🔴 **A large page fetch is a token bomb. There is now a ceiling on the total.** One 400 KB page
  pulled into a review billed **273,018 input tokens** for an 813-character question, because each
  tool round re-sends the whole conversation — the cost is quadratic in the number of steps, and
  the old budget counted *pages*, not bytes. A single panel run then pulled a 224 KB, a 238 KB and
  a 386 KB page on three different channels, so this is the common case, not the tail. Two
  changes: a page over 100 KB is called out at the moment it is fetched, and a channel may now
  fetch **1 MB of page text per review** in total, after which further fetches are refused with an
  explanation the model can act on. The per-page ceiling is deliberately unchanged — truncating a
  long statute mid-section is a worse failure than an expensive review. The ceiling is set above
  the heaviest honest run measured here (706 KB across 8 pages), not at a round number.
- 🔴 **The Gemini direct channel does have a depth knob after all.** The previous release stated
  it did not. That conclusion came from sending `thinking_level` at the top level of the request,
  getting `400 Unknown parameter`, and reading it as "the feature does not exist". It belongs
  inside `generation_config`. Measured by the token meter, one sample per arm: no knob → 391
  thought tokens, `minimal` → 0, `high` → 306. **A 400 answers "not like that", never "not at
  all".**
- **Codex gets the same page-opening fallback the Gemini CLI channel already had.** The previous
  release said this was impossible because codex had no MCP tools — a conclusion drawn by *asking
  the model*, which answered `NONE`. Codex loads its tools lazily and only sees them after a tool
  search, so the question was answered from an empty list. It has nine servers and can call them.
- **Two reporting corrections.** The one-shot `--ask` path said the citation check was "disabled
  with `--no-citecheck`", naming a flag you never passed. And the direct Gemini channel printed no
  telemetry at all — no tokens, no searches, no grounding — because the reporting block is keyed
  on channel kind and that kind was never added to it.
- Self-test grew to **115 checks**, including: the tier list has exactly one home, a removed tier
  is refused, `deep` really doubles what it claims to double, no channel returns the retired
  field name, and every dispatchable channel kind both describes its web access and prints
  telemetry.

## 1.5.0 — 2026-08-08

**Three new vendors, and a documented switch that does nothing.**

- **New channels: MiMo v2.5 Pro (Xiaomi), Grok 4.20 (xAI) and Nemotron 3 Ultra (NVIDIA).** The
  Nemotron one is **free** — the first channel here whose model costs nothing, so the only reason
  to drop it is wall-clock. All three are reachable with the `OPENROUTER_API_KEY` you already
  have; MiMo and Grok can also run on the vendor's own key, which buys more (below).
- **One key now reaches six model families.** `OPENROUTER_API_KEY` alone gets Kimi, Qwen, Gemini,
  MiMo, Grok and Nemotron. That is enough of a panel to be useful without opening a single extra
  account, which is the shape a first install should have.
- 🔴 **Both new vendors return HTTP 200 for an invented parameter.** Neither validates unknown
  top-level fields — they silently drop them. So on those APIs a 200 is *not* evidence that a
  setting took effect, and every wire parameter below was judged by a meter or an error instead.
  If you are configuring either vendor yourself, assume nothing from a successful response.
- 🔴 **MiMo's documented search switch does not work.** The vendor's FAQ says online search is
  enabled with `forced_search: true`. Measured: that and four other spellings all return 200 and
  all leave the model unable to search. What works is the tool form — and it is strong: one call
  ran 5 searches and **opened 25 whole pages**, returning a citation with a title and summary for
  each. MiMo also has thinking **off** by default; the harness switches it on explicitly.
- 🔴 **xAI has no server-side search on `/chat/completions` at all.** `live_search` there is now
  `410 Gone`. Search lives on the Agent Tools API (`/v1/responses`), where it runs an agentic loop
  that opens pages, and its citations carry character offsets into the answer. `x_search` over X
  is available too, off by default. That model also **rejects `reasoning_effort` outright**, so
  `--tier` does not reach it — stated rather than faked with a setting that parses and is ignored.
- 🟢 **One channel now reports what the call cost.** xAI returns a per-call price, calibrated here
  against the published rates to the cent. No other channel does this.
- **Channels can now be on here and off in your copy, or the reverse** (`distribution` in
  `channels.json`). Three models are reachable both through OpenRouter and through the vendor's
  own API; the direct route is off by default because it needs another account. `--dry-run` shows
  which is which, and turning one on is one `enabled: true`.

Fixes, all three found while wiring the above:

- **A provider error mid-stream was reported as our own empty output.** OpenRouter delivers such
  errors as an `error` event inside an HTTP **200** response, and the parser never read them. A
  rejected request looked like a silent failure with no cause. It now names the provider's reason.
- **`tools` never reached the call.** One channel's registry entry declared its tool list and the
  code fell through to a hard-coded default that happened to be identical — so the setting was
  decorative and editing it would have changed nothing.
- **The self-test could have stopped isolating the network.** It replaced a function by name, and
  in Python assigning to a name a module no longer has *creates* it rather than failing — so a
  rename would have left the suite making real, billable calls while passing. Now asserted.

`PRIVACY.md` is corrected in this release: it described the personal-data gate as blocking by
default, which stopped being true in 1.4.x. It warns and sends; `--strict-pii` restores the block.
A privacy document that overstates its protections is worse than one that admits their limits.

## 1.4.0 — 2026-08-07

**A ninth channel, and the finding that made it worth building.**

- **`goog36flash`** — Gemini 3.6 Flash on Google's **own** Interactions API (`GEMINI_API_KEY`).
  That is now three transports to one Gemini: the Antigravity CLI, OpenRouter, and Google direct.
  Not redundancy — a control. Same model id, so any difference is the transport.
- 🔴 **Measured: the transport decides the grounding, and the advantage is Google's
  infrastructure.** `agy36flash` read `uscis.gov/policy-manual/volume-7-part-b-chapter-4` in
  1.12 s — a URL that returned HTTP 403 to a plain fetch three times. Probing `url_context` on a
  bare API key opened the same page, which settles it: the reach ships with the API, not with the
  subscription CLI.
- 🟢 **Citations with character spans.** Google's `url_citation` annotations carry `start_index`
  and `end_index` into the answer, so "which sentence does this source support" is mechanical.
  No other channel offers this. 🔴 Caveat: `google_search` citations are
  `vertexaisearch.../grounding-api-redirect/...` wrappers, not publisher URLs — only
  `url_context` citations are real, and the harness counts them separately.
- **`--ask "question"`** — one-shot lookup, answer printed to stdout, ~20 s, cheapest channel by
  default. The full round was previously the minimum unit of work.
- **The PII gate now warns and sends**; `--strict-pii` restores the refusal. `--allow-pii` still
  parses and is a no-op so existing commands keep working. **Secrets are refused always, with no
  override at any setting** — that has not changed and will not.
- **Cached input is reported.** Vendors disagree on whether their `input_tokens` field already
  contains the cached part (Meta: no, OpenAI: yes), so every channel now states its own rule and
  no report applies one rule to another's row.
- 🔴 **`billed in` is a billing meter, not a prompt size.** On a channel with server-side search
  the vendor re-runs inference per search and reports the SUM, so the figure routinely exceeds
  the model's context window. Relabelled after a 2 026 852 reading against a 1 048 576 window was
  correctly challenged as impossible.
- **Fixes:** bare shortness was graded as a refusal, failing correct short answers; a blocked
  host drained the page-fetch budget one URL at a time; `report.py` read a flag that had been
  renamed and would have printed a false reassurance on every future run.

All notable changes to this project are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); this project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.3.1] — 2026-08-07

### Fixed

- 🔴 **1.3.0 shipped without `report.py`, so the run report it advertises could not be generated.**
  The file list that decides what gets published is hand-maintained, `report.py` was never added
  to it, and every check passed anyway: the registry loaded, the self-test scored 91/91 *inside*
  the published tree, the privacy audit exited clean, and the build printed `clean`. The import
  sits behind a `try`/`except` that logs a note, so the feature would have failed politely and
  permanently on every machine that cloned the repository.

  The fix is not "remember to add the file". **The build now derives the requirement from the
  code**: it scans every shipped `.py` for imports of sibling modules and refuses to publish if
  any of them is missing. Verified by removing the entry again and confirming the build exits 1.

  This is the third time in this repository that a hand-maintained list has silently stopped
  matching reality. The general shape is worth stating: *a list that describes what the code needs
  is a claim, and a claim that nothing re-checks is eventually false.*

## [1.3.0] — 2026-08-07

### Added

- **Seven channels, and every one of them names its model.** `spark11`, `spark12cont`, `codex`,
  `agy31pro`, `agy36flash`, `kimik3`, `qwen38max`. A channel name used to be a vendor (`spark`,
  `agy`, `kimi`); it is now a model, because the panel grew past the point where a vendor name
  identified anything — two Spark checkpoints and two Gemini models run in the same round.
  **One channel = one model, enforced at load**: pointing a channel at a different model is
  refused, not warned about. The old names survive as aliases and as group words, so existing
  commands keep working.
- **A page-fetch tool for the OpenRouter channels.** Web *search* returns query-selected excerpts
  with elision markers, so a verbatim quotation assembled from them can splice two disjoint
  fragments into a sentence no page ever contained. `kimik3` and `qwen38max` can now open a page
  and quote the fetched text. Because the harness performs the fetch, "which URLs did the model
  actually open" becomes a list rather than an inference. The tool refuses non-http(s) schemes and
  any host resolving to a loopback, private, link-local (including the cloud metadata address),
  CGNAT, multicast or reserved address — re-checked after **every redirect**, because a public
  hostname can resolve to `127.0.0.1` and a public URL can redirect there.
- **`REPORT.md`, rendered from `diagnostics.json` on every run**, leading with the depth tier and
  flagging any model that differs from its channel's default. A tier is invisible in the output —
  a shallow review reads exactly like a deep one — so it must not depend on whoever writes the
  summary remembering to mention it. If the tier is missing, the report says so loudly instead of
  printing a tidy placeholder.
- **Token usage and subscription state for the Codex channel.** It reports no *tool* telemetry —
  it never says which pages it opened — and that had been written down as reporting nothing at
  all. It emits full token usage, and the weekly subscription window can be read before a run
  without spending a token.

### Fixed

- 🔴 **A URL-parsing bug in the verification layer was billed as a network failure and retried a
  paid call.** The citation checker could raise on a bracketed IPv6 URL — which happens as soon as
  a review discusses IPv6 at all — and the caller reported it as a transport error and re-ran the
  whole streaming request. An accounting step that runs *after* a paid call must not be able to
  fail that call.
- 🔴 **A counter named for the rarest cause was fed every cause.** One channel's failure counter
  was documented as "a permission denial discarded the run", and it counted ordinary fetch
  timeouts too — so a failed download was reported as the catastrophic bug and sent readers to the
  wrong fix. Denials and tool errors are now separate, and the channel's own stated reason for
  stopping is surfaced instead of being parsed past.
- **A shared helper reported every OpenRouter failure under the first channel's name**, so a
  `qwen38max` error announced itself as a `kimik3` error.

### Changed

- Documentation now states which claims are **measurements from a three-channel round** rather
  than quietly restating them as if they covered all seven. A number is worth the run it came
  from.
- `INSTALL.md` carries an instruction block addressed to AI assistants: do not offer to set the
  user's API keys, do not ask for a key in chat, do not read one back. An assistant that sets a
  key must first receive it, and the conversation is written to disk, replayed into later context
  and often archived — a key that has appeared in a transcript is leaked and must be rotated, not
  deleted.

## [1.2.1] — 2026-08-02

### Fixed

- 🔴 **A command-line channel was reading the instruction file of whatever directory you launched
  from, and sending it to the vendor.** One agent CLI injects the `CLAUDE.md` of its working
  directory into the model's context, and its own `--ignore-rules` flag does not stop it — that flag
  covers the agent's persona files, not this. Asked how it knew a line from a project instruction
  file, the model answered that the file had been *"injected into my initial system context by the
  harness under a Project Context block"*, then quoted the sentence and located it correctly. The
  same probe run from a scratch folder answered *"NOTHING IN CONTEXT"*.

  It cost twice. **Independence**: a reviewer that has read your own instructions is not a second
  opinion, and in one live round a channel cited the project's own instruction file back as
  corroboration. **Confidentiality**: that file reached the vendor on every call, *outside* the
  outbound gate, which only ever scanned the brief — and this harness is normally launched from a
  project directory, whose `CLAUDE.md` routinely names other repositories, clients or matters.

  That channel now runs from a neutral scratch directory. Every path the harness passes to a
  subprocess was already absolute, so nothing else changes. The two other command-line channels were
  unaffected: each already set its own working directory, for unrelated reasons.

## [1.2.0] — 2026-08-01

### Added

- **Every run now ends with a citation existence check.** What used to be a separate command you
  had to remember (`citecheck.py --resolve-urls`) runs automatically; `--no-citecheck` disables it.
  Results are printed and recorded in `diagnostics.json` under `citations`.

  The reasoning is worth stating, because it decides the design. There are two questions about a
  citation and only one is answerable everywhere: *did the model open this page* needs the
  channel's own tool telemetry, and the Codex channel reports none at all; *does this page exist*
  needs only a fetch, so it works on every channel. Existence is the weaker question and the
  universal one, and it catches the dangerous shape — a fluent, correct-sounding review citing
  pages that were never opened. And a verification step that depends on remembering runs least
  often when the run was rushed, which is the same moment nobody re-reads the citations by hand.

  It deliberately **does not affect the exit code**. One measured "dead" citation was a query for
  a release tag that does not exist — the 404 *was* the answer. Failing a run on that teaches
  people to ignore the check. `BLOCKED` and `UNKNOWN` are never reported as fabrication, and when
  the per-channel cap applies, the number of unchecked URLs is stated rather than dropped quietly.
- **Contact and reporting section** in both READMEs: issues, discussions, private security
  advisories, and the maintainer's professional links. There is deliberately no email — see below.
- Maintainer identity is now generator configuration rather than literal text, so a fork rebuilds
  with its own contact details instead of inheriting the author's.

### Fixed

- 🔴 **The published `LICENSE` named the wrong copyright holder** for the entire life of the 1.1.0
  release. The generator rewrites the author's given name out of technical documents so that no
  machine-specific identity ships, and that substitution also hit the copyright line, replacing the
  first name with the generic placeholder and leaving the surname beside it. The build reported
  clean throughout, because a per-file allowlist had told the leak sweep to skip `LICENSE` —
  **an allowlist entry is a promise that a file is fine, and nothing ever re-checks the promise.**
  The allowlist is gone; the maintainer credit is generator configuration filled in *after* the
  substitution runs, and the sweep exempts exactly that configured value.
- **`SECURITY.md` pointed at a vulnerability-reporting channel that did not exist.** It told
  researchers to use GitHub's "Report a vulnerability" button while private vulnerability reporting
  was disabled on the repository, so the button was not there. Enabled, and verified anonymously.
- **The "binary not found" advice named specific channels** (`--skip codex`, `CODEX_BIN=…`), so a
  user whose *other* channel failed was told to reconfigure Codex. It now names none.
- **`selftest.py` had hardcoded the channel list**, so adding a channel to `channels.json` turned
  every *exclusion* case red while the tool was working correctly. Expectations are derived from
  the registry: an inclusion case may name its input, an exclusion case must compute the complement.

### Known limitations

- Deep-research modes are not reachable — they are separately metered products at both vendors, not
  a switch on a chat model. See `TECHNICAL.md` §9 for the vendor's own refusal message.
- Citation *grounding* (did the model open the page) needs a channel event log, which only the
  Antigravity channel exposes. For Codex only *existence* can be checked — which is what the
  automatic check does.
- **There is no contact email, on purpose.** The address on this repository's commits is GitHub's
  no-reply relay: it attributes commits correctly and has **no mail exchanger at all**, so mail to
  it is discarded without a bounce. A reporting channel that silently swallows a bug report is
  worse than an absent one. Use issues, discussions, or the private advisory form.

## [1.1.0] — 2026-07-31

First public release. Everything below was verified by running it, not by reading it.

### Added

- **Diagnostics for AI-assisted debugging.** Every run writes `run.log` (appended per line, so it
  survives a kill) and `diagnostics.json` (structured: environment, plan, per-channel telemetry,
  problems). Each problem carries a plain-language cause and a suggested fix drawn from a table of
  known failure signatures. Both files are scrubbed of secrets and personal data by construction,
  so they can be pasted into a chat or attached to an issue without review.
- **Crash handler.** An unexpected exception now produces a scrubbed diagnostics file instead of a
  bare traceback that vanishes with the terminal window.
- **`selftest.py`** — ~50 behavioural checks covering graceful degradation, channel selection and
  redaction. Costs nothing, contacts no vendor.
- **Automatic end-marker instruction.** The harness verified the end-of-review marker but never
  asked the model to emit one, so a brief written by anyone who had not read the docs came back
  `PROBLEM` on all three channels with a good review inside. The instruction is now appended when
  the brief does not already contain the marker.
- **Automatic re-ask on zero citation grounding** for the Antigravity channel. Measured 0/3 → 8/8
  grounded, 3 dead URLs → 0, tool calls 14 → 72. Exactly one extra attempt, announced before it is
  spent, both transcripts kept.
- **`citecheck.py --resolve-urls`** — checks whether cited URLs *exist*, with no event log
  required, which makes it the only mechanical citation check possible on the Codex channel.
  `BLOCKED`/`UNKNOWN` are never reported as fabrication.
- Repository documentation: plain-language `README.md` (+ Russian translation), `TECHNICAL.md`,
  `INSTALL.md` with four install methods including plain file copy, `TROUBLESHOOTING.md`,
  `SECURITY.md`, `CONTRIBUTING.md`.
- CI running `selftest.py` on Linux, macOS and Windows. It needs no credentials, because no test
  contacts a vendor.

### Fixed

- **Personal-data gate fired on its own documentation.** The date-of-birth and passport patterns
  accepted *any* character after the label, so the sentence "blocks a labelled date of birth
  unless you pass `--allow-pii`" tripped the gate. Both now require a value that actually looks
  like a date or an identifier. This class of bug is worse than it looks: a check that fires on
  clean text teaches users to pass the override by reflex, and the override disables the whole
  class. The prose that broke it is now a permanent negative control.
- **Fourth instance of the same trailing-`\b` trap**, found while fixing the above: a trailing
  `\b` after a label that ends in a full stop — `d\.?o\.?b\.?\b`, `passport no\.\b` — can never
  match, because between the final `.` and the following space there is no word boundary. Both are
  non-word characters. The abbreviated forms were therefore undetectable.
- **A credential in an exception message printed to the console in full.** The diagnostics *file*
  was scrubbed but stdout was not, and stdout is archived and replayed into model context — the
  same exfiltration surface. Redaction moved to the single logging choke point.
- `bearer` in the secret table sat in the labelled-assignment branch, which requires the delimiter
  *after* the label, while a real header is `Authorization: Bearer <token>` and puts it before.
  The one shape it was added for was the one shape it could never match. Now its own pattern.
- Two routing faults: `--only http` was documented and accepted but died on an internal lookup;
  and a flag could silently overturn the route on the expensive channel, printing "excluded by
  name" directly above the line that ran it. The latter is now a hard stop naming both sides, not
  a precedence rule.
- `--system` resolved preset names against the current directory, so they only worked while
  standing in the skill directory; `--dry-run` returned before validating the brief and preset.

### Security

- Outbound gate: 9 secret detectors (no override) and 7 personal-identifier detectors
  (`--allow-pii` to override). Reports kind and line number, never the value.
- Redaction is a substitution, never a truncation. A "mask" that kept 60 characters of a 48-character
  key kept all of it — that is how a live key once reached a transcript.
- `doctor.py` now probes **every** pattern in both tables, derived from the tables themselves, so a
  newly added pattern fails the check until it is given a probe line. Coverage had been lopsided in
  the wrong direction: the class with a human override had six tests, the class with no override
  had one.

### Known limitations

- Deep-research modes are not reachable — they are separately metered products at both vendors, not
  a switch on a chat model. See `TECHNICAL.md` §9 for the vendor's own refusal message.
- Citation *grounding* (did the model open the page) needs a channel event log, which only the
  Antigravity channel exposes. For Codex only *existence* can be checked.
- `--resolve-urls` is a separate command; it is not yet run automatically at the end of a review.

[1.2.0]: https://github.com/igorsaevets/ai-second-opinion/releases/tag/v1.2.0
[1.1.0]: https://github.com/igorsaevets/ai-second-opinion/releases/tag/v1.1.0
