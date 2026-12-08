# MiMo Code CLI (kind `mimocli`) — how to feed it without the re-read loop

Updated R206 (2026-12-07). Channel `mimov26pro`: model `xiaomi/mimo-v2.6-pro` through the `mimo`
CLI (metered Xiaomi API). The channel itself is LOCAL-only; the kit ships the kind and this note.

## The one rule

**Big material goes INLINE or to the API twin (`ormimopro`) — never as attached file paths.**

Upstream bug XiaomiMiMo/MiMo-Code **#2574** (open since 2026-09-28, no maintainer response as of
2026-12-07): when a message carries file attachments, the CLI stores its
"[Attachments] … read them with the Read tool" reminder in the session prompt and re-injects it
into **every later step** — the model re-reads the same file in a loop. The issue's reporter
counted 20 re-reads in 25 assistant steps, and a triple-repeat "stop re-reading" reminder did
**not** break the loop, so prompt-level fixes are mitigation, not a cure. Root cause named there:
`Session.resolvePrompt` returns the stored session prompt on every step.

Mechanism caveat: this harness pipes the brief as TEXT via stdin and never uses `--file`/`@`
(opencode docs: only those create attachment parts; a bare path in text stays text), so the
CLI-level reminder may not be the exact trigger on our side — the model re-reading the paths
with its own Read tool produces the same loop shape. The guidance below holds either way.

Measured on this harness (2026-12-07):

| Shape | Result |
| --- | --- |
| 63K chars handed as PATHS (refs mode, `--attach`) | TIMEOUT 2400 s, no answer (the known E-137 face) |
| Same channel, 12.6K brief inline via stdin | answered in 585 s |
| API twin `ormimopro` (OpenRouter), 69K brief inline | answered without trouble |

## What to do

- Brief ≤ ~25K chars → pass it inline (`--brief file.md` pipes the **content** via stdin; stdin
  text never engages the attachment machinery).
- Bigger material, or `--attach` files → route the question to `ormimopro`: API channels receive
  attachments INLINE (`_attach_inline`), so the CLI bug cannot engage.
- Harness side (R206): `call_mimocli` prepends a read-once line when the brief carries the refs
  block, and logs a loud warning when attached paths total more than 50K bytes. Treat that
  warning as "move this to ormimopro", not as noise.
- A TIMEOUT on this channel with big attached paths is this bug until proven otherwise — do not
  burn a retry on the same shape: the retry costs the full 40-minute timeout.

## Before building anything deeper

Re-check #2574 (and the related #2504, #2582, #2886, #2444, #2714) first — an upstream fix or a
new flag supersedes everything above.
