# AI Second Opinion

Ask several outside AI models the same question in parallel - Codex, Gemini, Grok, Kimi, Qwen and others - and get a
second opinion on code, plans or documents. Every answer is checked for real work: the brief answered, the sources it
cites opened, nothing silently empty.

This is the plugin directory edition: https://github.com/igorsaevets/ai-second-opinion/tree/directory

## Before you install

- Python 3.9 or newer on `PATH`: the skill runs `orchestrate.py` from its own folder.
- At least one reviewer you can reach: a vendor CLI you are signed in to, or an API key.

## Install

Install this folder with `agy plugin install`, giving it the address of this folder on the `directory` branch:
https://github.com/igorsaevets/ai-second-opinion/tree/directory/plugins/model-orchestration

The Antigravity App, the Antigravity IDE and the `agy` CLI read the same plugins folder, so one install serves all
three. Then ask «Check that my second-opinion setup is ready»: the skill runs its doctor and names what is missing.

## When Antigravity is one of the reviewers

A review that asks Antigravity runs `agy` headless with a permission file of its own, inside that review's run folder:
the shell and every MCP server that is not a search or page-reading one are closed for that run. That needs an `agy`
that takes `--settings`; with an older one the run uses your own agy permission settings, and the doctor and the run
log both say so - update agy. Nothing global is changed.

To update, install it again the same way: it replaces the installed copy. The doctor and every real review say when a
newer release exists; nothing is downloaded or installed for you.
