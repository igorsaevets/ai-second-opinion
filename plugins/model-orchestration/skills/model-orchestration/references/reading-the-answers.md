# Reading what a panel returned — the context problem, and the two artifacts that answer it

Read this when a round lands, before deciding whether to read the answers in the current turn.
`SKILL.md` §10 carries the one-line rule; this file carries the reasoning and the measurements.

## The problem, in the operator's own words

the operator, 2026-08-19:

> Пока ИИ запускает оркестрацию, у него уже окно часто заполнено на 350K+. А чтобы читать и
> анализировать ответ, лучше чтобы окно было почти пустое.

He is describing a measured failure, not a worry. The session that ORDERS a panel has spent its
context getting to the point of being able to order one — reading state, reading code, writing the
brief. The panel then returns more text than that session has room to think about.

**What it looks like when it happens.** Round 46 of the AOS project: an 18-channel panel, $3.97
spent, 17 answers on disk. Three of them — GROKBUILD 199 738 B, SPARK12CONT 66 955 B, SPARK11
40 782 B, **307 475 B total, including the largest and most expensive answer of the round** — were
never opened by anyone. The round then reported "18 launches, 17 answers"; both numbers were wrong
(the round had 24 launches and 22 answers). No
refusal, no error, no warning. Just three files nobody read and a summary that did not know they
existed.

The proximate cause was a hand-built reading list. The reason the list could be built by hand and
still look complete is that the run log was short by exactly the channels whose size was never
recorded — see `HANDOFF.md` below. But the reason a reading list gets built at all, rather than
"just read all of them", is context pressure. Both halves are now instrumented.

## The two artifacts

**`HANDOFF.md`** — written from `os.listdir(outdir)`, never from the run's own records. Lists
every answer file with bytes, an estimated token cost to read it, and whether its last non-empty
line is the end marker; then the total read cost; then files on disk no channel record claims;
then channels that ran and wrote nothing; then a ready-to-paste prompt for a fresh context.

Why a directory listing and not a projection of `results`: a manifest built from the records
inherits whatever the records already got wrong, which is exactly the blind spot it exists to
catch. A `listdir` can report a file nobody remembered — and can catch a file some other process
wrote into the same folder.

**`REPORT.md`** — telemetry only: who answered, with which model at which depth, in how long, at
what token and dollar cost, with how many citations and how many of them resolve live. It says
**nothing about what any reviewer actually said**. That boundary is deliberate; see below.

## The decision, and who makes it

The harness prints the read cost and **does not decide**. It cannot see how full the caller's
context is, and a harness that guessed would be asserting a fact it has no instrument for — the
class this project keeps paying for.

The rule for the caller:

> **If the answers total more than ~40 000 tokens and the session is already large, do not read
> them in the same turn.** Report the round's telemetry, hand back the `HANDOFF.md` prompt, and
> let a fresh context do the reading. A panel read carelessly at 350K is worth less than the same
> panel read properly after `/compact` — and costs the same money either way.

The number is a rule of thumb, not a measurement: what matters is the ratio to the room left, and
only the caller can see that. When in doubt, defer — the cost of deferring is one paste, and the
cost of not deferring is a round nobody can prove was read.

## v2 (R72, 2026-08-31): make «read it yourself, now» the common case

the operator asked for the deferral to become the exception, not the norm, with two levers — his words:
the orchestrating AI should read the answers **itself** rather than telling a sub-agent to, which
needs the answers smaller («писать в промте для ИИ моделей, чтобы в финальном ответе они писали
максимум 20K символов»); and it should read them **starting from the smart models** («Spark 1.2,
Kimi K3 max, Qwen…»), leaving the Flash-class for «если уже осталось контекстное окно».

Both are mechanism now, not advice:

- **`--answer-cap`** (default **20 000 chars ≈ 5K tokens**, `0` = off) appends a length
  discipline to the payload: bound the FINAL answer, not the thinking — full depth stays, the
  essence gets written. Deliberately a prompt instruction and never `max_tokens`: a token
  ceiling cuts mid-sentence and starves reasoning models (R43/R47). Deliberately with an escape
  hatch: a reviewer may exceed the cap to keep a MATERIAL finding, and must append
  `TRUNCATED-BY-LIMIT` if it dropped one to fit. The knob is judged by the meter that comes
  back: `HANDOFF.md` and the console name every answer over the cap and every declared
  truncation — re-run just those channels with `--answer-cap 0` when it matters.
- **`read_order`** (per channel in `channels.json`: 1 frontier reasoners, 2 mid,
  3 flash-class + measured-weak) sorts the `HANDOFF.md` table, so the table **is** the reading
  order. Open the 3s last; out of room, they wait for the next prompt (never a skim). It is advice to the READER only — dispatch
  never consults it, and no vendor ever sees it.
- The resume prompt and the run's own tail both now carry the same protocol line, because the
  strongest placement this project has measured is the instruction at the decision point.

Why the cap is in **characters** and not tokens — the operator's own reasoning, 2026-09-01, kept
because it decides how the instruction is worded: «писал именно символы, потому что мне
кажется, что бы посчитать токены, ей надо больше напрягаться» — a model can count characters
far more cheaply than it can estimate its own tokenizer. The cap is also per answer, per
model — 20K from *each* reviewer, not a pool. The meter in `HANDOFF.md` accordingly measures
`len(text)` in characters (bytes would flag a Cyrillic answer at half the promised length).

### v3 (R74, 2026-09-01): the ★ mandatory minimum — Idea 3

the operator: «читать ИИ самому самую умную, если запустил standart панель. А в cheap panel читать
самому Spark». The floor under the smart-first protocol: whatever the context pressure, the
ordering session itself reads at least the strongest voice — never delegated, never deferred.
Mechanism: `must_read: true` on a channel in `channels.json` (was `spark12cont` until
Spark Contributor was retired on 2026-12-16; since then the Muse Ember 1.1 voices — `ocember11go`
and its cascade twins `ember11`, `orember11`, `ocember11free` — Meta's one cheap voice, which sits
in both panels as `spark12cont` did; whether Ember is also the strongest voice of either panel
has not been measured). `write_handoff` sorts the ★ row first within its tier,
prints the rule under the table and in the resume prompt, and the ★ answer is read before even
a deferred round's telemetry report. Move the flag in the registry as models rotate.

### v4 (R115, 2026-09-21): read the WHOLE answer — unsolicited observations carry the most value

SKILL.md §10 tells the operator to include "what are we missing" in every brief. But the HANDOFF
template did not tell the READER to look for unsolicited observations in the answers. Past rounds:
the highest-value finding was not an answer to a question asked — it arrived under "what are we
missing" or as a blind-spot flag. Now stated in the HANDOFF template (both the English reading
order section and the Russian resume prompt).

### v5 (R125, 2026-09-25): name the UNASKED section explicitly — "read everything" is not enough

the operator: iron-note-backend panel session delegated reading to sub-agents; those sub-agents
focused on answers to the brief's questions and **skipped the UNASKED sections entirely**. The v4
instruction said "read the ENTIRE answer" — but the reader parsed "entire" as "all the Q&A
sections", not as "all sections including ones that answer questions nobody asked."

Fix: all three reader-facing instructions (HANDOFF English, HANDOFF Russian resume prompt,
SKILL.md §10) now **name the UNASKED section by its literal heading** rather than describing it
abstractly. The HANDOFF English section additionally says "Do NOT read only the answers to your
questions" — the negative form, because the positive ("read everything") was already there and
did not work.

The channel-facing UNASKED instruction (`orchestrate.py`, appended to the system layer since R115)
is unchanged — channels already produce the section reliably; the gap was on the reading side.

### v6 (R193, 2026-11-22): read the answers that are ready while the rest of the round runs

the operator, 2026-11-20, after a panel whose 13 voices had answered by 23:30 while one slow MiMo session held the
round open until 00:59: «ИИ агент, который запускает второе мнение, знает, что можно читать ответы уже тех моделей,
которые ответили, и что бы помнил, что надо прочитать и другие когда закончат. А если прошло к примеру 2 часа и
какая-то модель не давала ответ, значит ее пропускает или читает что есть.» The same audit: one voice died in 22 s,
wrote no file, and its reader told him for two hours that it was «still working»; the reader also grepped the
answer the operator's rule says is never read.

Mechanism:

- **`PROGRESS.md` + `progress.json`** in the run folder, rewritten by the harness at every start and every end of a
  channel (atomic replace): ANSWERED (file, size, ~tokens), RUNNING (since, its registry time limit), FAILED (when,
  why - within seconds of the failure), PARTIAL, NEVER READ (not named, not offered, not counted), the fallback and
  retry rows as they start, ENDED at the end. The ★ / `read_order` sort is the same as HANDOFF's.
- **`READING.md`** - the READER's file in the same folder: one `## <FILE>.md` heading + findings per answer read.
  The harness only parses the headings. It is what survives `/compact`: the session's memory of what it read is
  otherwise in the context alone.
- **`orchestrate.py --progress <RUN_DIR>`** prints the state with the read column; **`--wait <RUN_DIR>`** blocks
  until there is an answer READING.md does not name, a new failure, the end, a harness that is gone (pid check), or
  `--wait-timeout` (540 s). Both read files only. In Claude Code run `--wait` with `run_in_background` - the session
  is woken when it returns; an agent without that runs it in the foreground with a tool timeout of 10 min or more.

The reading loop, in the prompt AFTER the launch (R205 И-2: the prompt that launched the panel after other work, or a
large context, does not start it - defer, never shrink): `--wait` -> read every TO READ file WHOLE, smart-first (a
section, a grep or a digest is not reading it) -> append its heading + findings to READING.md ->
`--wait` again, until ROUND ENDED. Every interim conclusion says how many voices it rests on. A voice still RUNNING
2 h after the launch (the operator's example; PROGRESS flags it): give the synthesis on the voices you have, name the
missing one and its limit time, and when it lands read it and say what it changes (agrees / new / contradicts). A
harness stopped at a voice's limit marks it FAILED, or PARTIAL when text came back - read a PARTIAL as partial.

Not built (yet): a reaper for a round killed from outside (its opencode sessions keep running on the shared service);
an index of live rounds for a session whose `/compact` summary lost the folder.

### v7 (R193 И-3, 2026-11-27): a round stopped from outside, a lost folder, never-read from the first byte

- **Lost the run folder** (a /compact summary that did not keep it): `orchestrate.py --rounds` lists the rounds of
  this machine from any project - RUNNING / ENDED / STOPPED FROM OUTSIDE, start, folder, project, answers. Then
  `--progress <folder>` and READING.md as in v6.
- **A round stopped from outside** (TaskStop, `taskkill`, a closed window): its guard - a small process started with
  the round, outside its process tree - stops the CLI processes the round still had running and interrupts its
  opencode sessions on the shared service, then writes `STOPPED FROM OUTSIDE` into PROGRESS.md and progress.json.
  A voice still RUNNING there will not answer; do not wait for it. `--rounds` reaps a round whose guard died too.
- **NEVER READ** answers are written into the hidden `.never-read/` from their first byte (gzip at the end): no
  plain file of them sits in the run folder while the round runs. Do not open, list or grep that folder.

## Alternatives considered, and why they were not built

**Have a model summarise the answers.** Rejected. The value of a panel is the *disagreement*
between independent reviewers; a summariser is a single point of failure that can drop the one
finding that mattered, and it would be the fourteenth model in a round whose whole point is that
no single model is trusted. It also costs money to hide information.

**Sub-agents read the files and return findings.** 🔴 SUPERSEDED as the default by v2 above
(R72, the operator: the main session reads the answers itself). The measured reasons stand: a sub-agent
inherits none of the session's context and no auto-memory, costs tens of thousands of tokens to
spawn, and returns a *summary* where the panel's product is the *disagreement*. It remains the
fallback for an uncapped giant round that genuinely cannot fit — and then only WITH
`HANDOFF.md`, never with a hand-assembled list. **Count the files before you count the tasks.**

**A mechanical cross-channel digest** — extract each review's own headings and its bottom-line
block, so 320 KB becomes ~10 KB with the full text still on disk. Not built, and it is the most
interesting of the three: it needs no model, costs nothing, and cannot fabricate. It is on the
backlog. The reason it is not obviously right: it keys on structure the reviews are *asked* to
have and are not *forced* to have, so a channel that formats differently would be silently
under-represented — a digest that quietly drops one voice is worse than no digest, because it
looks like coverage.

## The boundary: the harness measures the RUN, not the ANSWERS

Worth stating plainly, because it surprises people: nothing in this harness reads a review for
meaning. There is no comparison script. `REPORT.md` will tell you that eleven channels answered
and which of their URLs are dead; it will not tell you that nine of them said the same thing and
two disagreed. **That synthesis is done by hand, by whoever reads the files.**

That is a deliberate boundary and not an oversight — mechanical text comparison across models
that answer in different languages and formats produces confident nonsense, and the one thing this
project refuses to ship is a confident-looking artifact that has not verified what it asserts.
It is also the harness's biggest open question; it is in the panel brief for round 48 as question 2.
