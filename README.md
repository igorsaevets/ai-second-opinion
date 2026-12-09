# Model Orchestration: the plugin directory edition

This branch holds the edition of the **Model Orchestration** plugin that Claude's plugin directory reads. The kit's
build generates it from the same source and version as the full kit on the
[`main` branch](https://github.com/igorsaevets/ai-second-opinion). Nobody edits it by hand.

## What the plugin does

It asks several other AI models the same question in parallel (about a plan, a document or a piece of code) and
puts their answers side by side, with a check that each reviewer actually did the work. The reviewers are the
command-line tools and HTTP APIs that you have installed and signed into yourself. The plan of who runs is printed
before anything is sent or spent, and `--dry-run` sends nothing.

## How this edition differs from the full kit

- Each reviewer runs in the restricted mode that the full kit also uses by default. For example, Claude Code gets
  its web and read tools only, Codex runs in its read-only sandbox, and opencode runs on a private server that
  denies everything except reading and web search. The full kit's per-run options that loosen a reviewer's tool
  approvals are not in this edition.
- It installs no hooks and writes no settings of Claude Code or of any other tool. The Antigravity reviewer gets a
  permission file inside its own run folder, and nothing global changes.
- It never downloads or installs anything. Updates come through the plugin directory (`/plugin`).
- Two reviewer channels are left out. The Kimi CLI's non-interactive mode approves tools on its own, and the full
  kit runs Muse Code with tool approvals off.
- The full kit's developer tooling (its test suite, helper scripts and hook checker) is not shipped.

## Install

In Claude Code, run `/plugin` and pick **Model Orchestration** from the directory once it is listed. The full kit,
with every channel and option, installs from the `main` branch. Its
[README](https://github.com/igorsaevets/ai-second-opinion#readme) explains how.

## Files

- [`plugins/model-orchestration/`](plugins/model-orchestration/): the plugin. Its README says what it runs, what
  it sends and what it writes.
- [`PRIVACY.md`](PRIVACY.md): what leaves your machine and who receives it.
- [`SECURITY.md`](SECURITY.md): how to report a vulnerability.
- [`tools/gate.py`](tools/gate.py): the check CI runs on every push to this branch. It fails if a switch that
  changes permissions or settings reaches the tree, or if a Python file does not compile.

## License

MIT. See [`LICENSE`](LICENSE).
