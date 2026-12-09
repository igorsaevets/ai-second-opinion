# Security

## Reporting a vulnerability

If the problem is already public, open a [GitHub issue](https://github.com/igorsaevets/ai-second-opinion/issues).
If it should stay private for now, use
**[Report a vulnerability](https://github.com/igorsaevets/ai-second-opinion/security/advisories/new)**. It opens a
private advisory that only the maintainer can see. There is no security email: the address on this repository's
commits is GitHub's no-reply relay.

## What this edition does and does not do

- It runs only when you ask for a review. Nothing starts on its own, and it installs no hooks.
- It sends your question, and the files you name, only to the providers of the channels that the printed plan
  lists. `--dry-run` prints the plan and sends nothing. If a secret turns up in what you send, the run stops before
  anything leaves your machine.
- It writes only its run folder and its own settings file in your home folder. It changes no setting of Claude Code
  or of any other tool.
- Its only automatic network request is a version check against this repository's release tags. It runs at most
  once a day, at the end of a review that you started, and `MODEL_ORCH_UPDATE_CHECK=0` turns it off. It downloads
  nothing.

The full kit's security notes, including the options this edition leaves out, are in the
[`main` branch's SECURITY.md](https://github.com/igorsaevets/ai-second-opinion/blob/main/SECURITY.md).
