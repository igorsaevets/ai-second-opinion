# Model Orchestration

Ask several other AI models the same question in parallel and get their answers side by side: a second opinion on
a plan, a document or a piece of code, with a check that each reviewer actually did the work.

## What it runs

Local Python scripts in this folder. They call the command-line tools and HTTP APIs that you have installed and
signed into yourself (for example Codex, Antigravity, Grok Build, Qwen Code, opencode, or a provider's API with your
own key). Nothing runs in the background and nothing starts on its own: a review runs only when you ask for one.

## What it sends, and to whom

Your question, and the files you name, go to the providers of the channels the run plans. The plan is printed before
anything is sent or spent; `--dry-run` prints it and sends nothing. Each provider's own terms apply to what it
receives.

## What it writes

Only its own files: the run folder with the answers and a report, and its own settings file in your home folder.

## What it never does

It changes no permission or sandbox setting of Claude Code or of any other tool, writes no other tool's settings,
installs no hooks, and never turns off a tool's permission prompts. Each Antigravity review gets its own permission
file inside that run's folder; nothing global is changed.

This edition and its documents: https://github.com/igorsaevets/ai-second-opinion/tree/directory. The full kit, with
more channels and options: https://github.com/igorsaevets/ai-second-opinion
