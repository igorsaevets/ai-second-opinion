# AI Second Opinion

Ask several outside AI models the same question in parallel - Codex, Gemini, Grok, Kimi, Qwen and others - and get a
second opinion on code, plans or documents. Every answer is checked for real work: the brief answered, the sources it
cites opened, nothing silently empty.

## Before you install

- Python 3.9 or newer on `PATH`: the skill runs `orchestrate.py` from its own folder.
- At least one reviewer you can reach: a vendor CLI you are signed in to, or an API key. The list, with what each one
  costs: https://github.com/igorsaevets/ai-second-opinion/blob/main/INSTALL.md

## Install

```
agy plugin install https://github.com/igorsaevets/ai-second-opinion/tree/main/plugins/model-orchestration
```

The Antigravity App, the Antigravity IDE and the `agy` CLI read the same plugins folder, so one install serves all
three. Then ask «Check that my second-opinion setup is ready»: the skill runs its doctor and names what is missing.

## When Antigravity is one of the reviewers

A review that asks Antigravity runs `agy` headless. When your `agy` takes `--settings`, the run gets a permission file
of its own: the shell and every MCP server that is not a search or page-reading one are closed for that run. If the
doctor reports the agy permission rules as stale, it prints the one command that fixes them.

An `agy` without `--settings` gets no file of its own: the review runs under agy's global permission file, whose rules
apply to every agy session, not only to reviews. An MCP server with a shell or write tools stays reachable there unless
that file closes it; the run's log says so, and updating `agy` gives reviews their own file again.

That global file is `~/.gemini/antigravity-cli/settings.json`; `patch_agy_permissions.py` adds its deny rules, after a
backup of the file.

To update, run the same `agy plugin install` command again: it replaces the installed copy. The session-start
update notice and the duplicate-key guard for `channels.json` are Claude Code hooks and do not run in Antigravity;
the doctor and every real round still say when a newer release exists.

More: https://github.com/igorsaevets/ai-second-opinion#readme
