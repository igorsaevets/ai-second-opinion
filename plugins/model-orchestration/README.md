# Model Orchestration

Ask several other AI models the same question in parallel and get their answers side by side: a second opinion on
a plan, a document or a piece of code, with a check that each reviewer actually did the work.

## What it runs

Local Python scripts in this folder. They call the command-line tools and HTTP APIs that you have installed and
signed into yourself (for example Codex, Antigravity, Grok Build, Qwen Code, opencode, or a provider's API with your
own key). Nothing starts on its own: a review runs only when you ask for one. Each review starts one small watcher
process of its own, detached from your terminal: it waits for that review to end, stops the command-line tools and
opencode sessions the review left running if it was stopped before it finished, and exits. It waits 26 hours at most;
`MODEL_ORCH_ROUNDS=off` turns it off.

## What it sends, and to whom

Your question, and the files you name, go to the providers of the channels the run plans. The plan is printed before
anything is sent or spent; `--dry-run` prints it and sends nothing. Each provider's own terms apply to what it
receives.

## What it reads and fetches

- **API keys.** An API channel reads its key from an environment variable you set (for example `OPENROUTER_API_KEY`,
  `GEMINI_API_KEY` or `XAI_API_KEY`); on Windows it also looks in your user environment variables, where `setx`
  saves them. The key goes with that channel's requests to its API. When a review runs an OpenRouter channel, it
  also reads your OpenRouter account's credit total before and after the run, to report what the run cost.
- **Pages a model asks for.** Some API channels can ask to read a web page during a review. The scripts fetch it for
  them and refuse anything that is not a public web address: local, private and cloud-metadata addresses are
  refused, checked after DNS and again after every redirect.
- **Cited links.** After a review, the citation check requests each web address the answers cite, behind the same
  public-address check, and marks the ones that do not open; it may look a Federal Register document number up in
  that site's public API. `--no-citecheck` turns it off.
- **Release check.** When you run `doctor.py`, and at the end of a review, at most once a day, it asks GitHub's public
  tags API whether a newer release of this plugin exists (no token is sent) and prints a note if one does. It never
  downloads or installs anything: updating stays your step (`/plugin`). `MODEL_ORCH_UPDATE_CHECK=0` or
  `NO_UPDATE_NOTIFIER=1` turns it off, and it is off when `CI` is set.
- **`doctor.py --online`**, and only with that flag, reads OpenRouter's model list (with your OpenRouter key) and
  its public list of each model's providers, to check that the configured models, reasoning levels and providers
  still exist.
- **The `premium/` scripts** run only when you start them yourself (`premium/premium_panel.py`): they send your brief
  to OpenRouter, OpenAI or Google's Gemini API, with your key for that service.
- **A missing command-line tool** is reported by name (Claude Code, Qwen Code and opencode with a link to the maker's
  install guide); nothing is installed for you.

## What it writes

Only its own files, all on your machine:

- **The run folder** you name: the answers, the report and the run's progress.
- **Working folders under your temp folder** for the command-line tools: a neutral starting folder, and, when the run
  folder is inside a project, the tools' working folders, so a tool does not load that project's instruction files (a
  later run removes the ones older than three days).
- **In `~/.claude/`** (the default place): `model-orchestration.local.json` (your settings, written only by
  `orchestrate.py --new-channel` and `upgrade.py`), `model-orchestration.accepted.json` (written by
  `routing.py --accept-settings`), `model-orchestration.update-check.json` (the release check's record),
  `model-orchestration.rounds/` (one small file per review, kept a week, so `--rounds` can list reviews and clean up
  a stopped one; `MODEL_ORCH_ROUNDS=off` turns it off), `model-orchestration.quota-state.json` (written when
  opencode's free allowance refused a voice) and `model-orchestration.shipped.json` (written by `upgrade.py`).
- **`upgrade.py`**, when you run it, keeps backups of the copy it replaced: the newest three, in a
  `model-orchestration.backups` folder beside the plugin's `skills` folder.

## What it never does

It changes no permission or sandbox setting of Claude Code or of any other tool, writes no other tool's settings,
installs no hooks, and never turns off a tool's permission prompts. Each Antigravity review gets its own permission
file in its working folder for that run when its `agy` takes `--settings` (an older `agy` runs on your own agy settings, and
the doctor says so); nothing global is changed.

This edition and its documents: https://github.com/igorsaevets/ai-second-opinion/tree/directory. The full kit, with
more channels and options: https://github.com/igorsaevets/ai-second-opinion
