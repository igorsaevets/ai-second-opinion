# Changelog

This copy inside the plugin holds the newest releases only: Anthropic's plugin directory does not inspect a file of 256 KiB or more, and the whole history is larger. The full file is `CHANGELOG.md` at the repository root: https://github.com/igorsaevets/ai-second-opinion/blob/main/CHANGELOG.md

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
- **Muse Code Spark channels removed.** The Spark models on the Muse Code CLI went with Contributor; Muse Wonder on Muse
  Code (`mcwonder10cont`) is unchanged and still runs only when named.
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

## Older releases

180 older releases: the full `CHANGELOG.md` at the repository root (https://github.com/igorsaevets/ai-second-opinion/blob/main/CHANGELOG.md).
