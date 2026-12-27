#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
routing.py - decide WHICH channels run and WHICH model each one uses, from a config file plus
overrides, so that "don't use 5.6 Sol, use 5.5 instead" never requires touching code.

Three override sources:
    1. channels.json                      the registry - the only place a model name lives
    2. --route "<free text>"              what Igor actually types, in Russian or English
    3. --skip / --only / --set            explicit flags, applied on top

They do NOT have a precedence order, deliberately. Where the flags and the route AGREE or address
different channels they compose; where they CONTRADICT - a flag re-enabling a channel the route
excluded - it is a RouteError, not a winner. An earlier version applied flags last and therefore
let them win silently: `--only codex --route "не используй codex"` printed
`- route: excluded by name` on the line directly above `[RUN ] codex`, and spent the expensive
channel anyway. A safety printout that contradicts itself is worse than none.

The resolved plan is ALWAYS printed before anything is spent. A router that silently guesses
which expensive model to run is worse than no router: the whole point of the feature is that
weekly limits ran out on one model and the run must go to another one, on purpose.

    python routing.py --route "не использовать 5.6 Sol, а использовать вместо нее 5.5"
    python routing.py --route "не используй Spark" --skip agy
    python routing.py --set codex=gpt-5.4 --only codex spark

Standard library only.
"""

import argparse
import datetime
import hashlib
import json
import os
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_REGISTRY = os.path.join(HERE, "channels.json")
# A byte-for-byte reference copy of the registry as it shipped, written by package.py into built
# trees only. Never loaded, never merged - it exists so that "has this been edited?" can be
# answered with the FIELD NAMES rather than a yes/no, both in the plan and by upgrade.py. It
# replaced `channels.sha256` in 1.8.0: a hash answers the smaller question and cannot answer the
# larger one, and two files answering one question is how the stale copy gets believed.
SHIPPED_REGISTRY_NAME = "channels.shipped.json"

# Ordered longest-first at match time. Russian and English both, because the override is
# whatever Igor typed in chat, pasted verbatim.
NEG = ["не использовать", "не используй", "не использовать для", "не задействуй", "не надо",
       "не нужно", "исключи", "исключить", "убери", "убрать", "выключи", "выключить",
       "отключи", "отключить", "без ", "кроме ", "минус ",
       "do not use", "don't use", "dont use", "skip", "without", "except", "exclude", "no ",
       # R153 И-12: «добавь grokbuild, за исключением codex» and «codex не нужен, возьми grokbuild» RAN codex (r153i11
       # Spark S4b; «за исключением» mine) - the grammar knew neither, so the name took the sentence's add.
       "за исключением", "исключая", "excluding", "пропусти", "пропустить", "не нужен", "не нужна", "не нужны"]
# R153 И-11 (r153i9 Grok G1): «вместо того чтобы» is «instead of doing», not the pronoun «вместо того» (И-8):
# «grokbuild вместо того чтобы использовать codex» ran codex and dropped grokbuild. The longest marker wins in _scan.
SUBST = ["вместо", "взамен", "заменить на", "замени на", "instead of", "replace with", "->", "→",
         "вместо того чтобы", "вместо того, чтобы", "вместо того чтоб", "вместо того, чтоб", "instead of using"]
# R153 И-8: «вместо него / них / этого» points BACK at what the sentence just named («не используй X, вместо него Y»,
# «kimik3, вместо него kimik3free»). One marker (the longest marker wins in _scan), so the pronoun is not lost and
# the name after it is never read as the target - r153i7 (MiMo Pro): «kimik3, вместо него kimik3free» ran the PAID
# kimik3 and switched the free kimik3free off, read as «kimik3 вместо kimik3free».
SUBST_ANAPHOR = ["вместо него", "вместо нее", "вместо них", "вместо этого", "вместо того", "вместо этих",
                 "взамен него", "взамен нее", "взамен них", "взамен этого",
                 "instead of it", "instead of them", "instead of that", "instead of this"]
_ADVERBIAL_SUBST = "вместо этого"      # «вместо возьми Y»: «instead» with no object of its own
_SUBST_ANAPHOR_SET = frozenset(SUBST_ANAPHOR)
ONLY = ["только", "лишь", "исключительно", "only", "just use", "nothing but",
        # R153 И-12 (r153i11 Grok G3): «no one but codex» ran the panel WITHOUT codex («no » won), «nobody but» refused
        "no one but", "nobody but", "none but", "no one except"]
# 🔴 ADD is the "default set PLUS this one" mode, and it exists because opt-in channels do.
# Added 2026-08-14 (round 38) with orgpt56terrapro, the first channel that is off unless asked
# for by name. Igor: «если скажут используй все модели, ее не использовать, а если скажут и 5.6
# Terra Pro, то используй.» ONLY could not express that - "только terra pro" drops the other
# twelve - and without ADD the sentence he actually says was a hard ROUTE ERROR.
#
# 🔴 THE BARE "и" IS DELIBERATELY NOT A MARKER, and this is the whole design risk. It is the
# commonest word in Russian and appears in briefs, channel prose and ordinary conjunctions
# ("spark и codex"), so accepting it would turn half of every sentence into a selection verb -
# the same over-matching that made a bare `5.6` route to the wrong model in this very round.
# Only unambiguous ADDITIVE phrases are listed, and "и ещё" is included because the "ещё"
# carries the meaning that "и" alone does not.
# 🔴 «включая» WAS MISSING AND IT IS THE WORD IGOR ACTUALLY USES. R43, verbatim: «он не должен
# запускаться, без явного: "Запусти все, включая Terra pro"». That exact sentence was a hard
# ROUTE ERROR - the router recognised the channel, found no instruction word, and refused. So the
# one phrasing named in the instruction that AUTHORISES the channel was the one phrasing that
# could not authorise it. Found by running his sentence verbatim instead of a paraphrase of it,
# which is the only way this class is ever found: every ADD word already here was one someone
# imagined, and «и ещё»/«плюс» were imagined by the same person who then wrote «включая».
# 🔴 R86 2026-09-14: «используй»/«поставь»/«выбери» ARE the ADD words a human types most
# naturally, and they were missing through R43 - «в codex используй 5.6 Sol» got «bare name is
# not an instruction», even though the comment in the error-raising branch (see apply_route)
# already named «используй терра» as the exact form the router SHOULD support. Added on Igor's
# «Исправь чтобы сработала: запусти второе мнение, но в codex используй 5.6 Sol». The SET-model
# semantics for ADD+model already existed (see the etype=="model" branch in apply_route); these
# words plug the marker gap. Longest-first sort at match time keeps «не используй» (11 ch)
# winning over the bare «используй» (9 ch), so NEG is not stolen.
ADD = ["и ещё", "и еще", "а также", "плюс ", "добавь", "добавить", "дополнительно", "вместе с",
       "включая", "включительно", "в том числе",
       "используй", "используем", "используйте", "используешь", "использует",
       "поставь", "поставить", "выставь", "выставить", "выбери", "выбрать",
       # R153 И-8: «возьми»/«бери» - «вместо X возьми Y» no longer hangs on a filler word staying unknown; after a
       # «вместо» target an ADD word introduces the replacement (apply_route).
       "возьми", "возьмите", "бери", "берите",
       "and also", "plus ", "add ", "including", "use ", "pick ", "choose ", "set "]
# 🔴 R153 И-11 (2026-10-17, panel r153i9): FOUR LISTS THE POLARITY AND ORDER RULES NEEDED AND DID NOT HAVE.
# «A -> B», «A, замени на B», «A replace with B» name the REPLACED channel first - the opposite of «Y вместо X». My
# И-7 fix made the word before every SUBST marker the replacement, so «kimik3 -> kimik3free» ran the PAID kimik3 and
# dropped the free one from 1.112.3 on (1.112.2 read it right; MiMo Pro P1, Grok G4). _swap_reversed turns them round.
_REVERSED_SUBST = frozenset(("заменить на", "замени на", "replace with", "->", "→"))
# After «только» an ADDITIVE word adds: «только добавь codex» ran codex ALONE in 1.112.4 (Spark S3) - the И-8
# collapse took «добавь» for «используй». «только используй / возьми / выбери codex» stays «only codex».
_ADDITIVE = frozenset(("и еще", "а также", "плюс ", "добавь", "добавить", "дополнительно", "вместе с", "включая",
                       "включительно", "в том числе", "and also", "plus ", "add ", "including"))
# The English negators both flips missed: «don't pick codex», «never use codex», «doesn't use codex» ADDED the
# expensive codex (agy A1, Grok G2, Spark S1, MiMo Flash F2); «don’t» (U+2019) is folded to «'» in _scan.
# R153 И-12 (r153i11 Spark S3, agy A5): «shan't / hasn't / ain't / mightn't / isn't use codex» still ADDED codex -
# every n't auxiliary is one list, shared with the second reader's _GUARD_NE_RE.
_NT_AUX = "do|does|did|wo|ca|could|would|should|must|need|sha|is|are|was|were|has|have|had|ai|might|may|ought|dare"
_NEGATOR = r"(?:не|нe|not|never|cannot|(?:%s)n'?\s?t)" % _NT_AUX
# «why not skip codex» is a suggestion to skip it: the H7 double-negation flip (1.112.5) ADDED codex (agy A5; 1.112.4
# excluded it). After «why / почему (бы)» a «not / не» is not a negator.
_WHY_NOT = re.compile(r"(?:why|почему(?:\s+бы)?)\s+(?:not|не)\s*$")
_APOSTROPHES = str.maketrans({"\u2019": "'", "\u2018": "'", "\u02bc": "'", "\x60": "'"})
# Connectives that hold a NEG word: «кроме того, добавь codex» is «moreover», not «except» (Grok G6). Dropped only
# before a comma, a colon, a dash or the end, so «кроме того дорогого codex» still excludes.
_NOISE = ["кроме того", "кроме этого", "без разницы"]


class RouteError(Exception):
    """Raised instead of guessing. An ambiguous route must stop the run, not pick a model."""


# 🔴🔴 USER CONFIGURATION LIVES OUTSIDE THE SHIPPED TREE. THIS IS WHAT MAKES AN UPGRADE SAFE.
#
# INSTALL.md tells people, in so many words, to open `channels.json` and set `"enabled": true` on
# a channel. Every upgrade path this kit ships then destroyed that edit, and none of them said so:
# `install.ps1`/`install.sh` MOVE the old tree aside and copy a fresh one; "just copy the files"
# overwrites it; and the PLUGIN path - the one the docs recommend, the one that updates itself
# with nobody running anything - replaces the whole cached checkout. Verified on the 1.6.0 tree,
# 2026-08-08: the shipped registry was the only home for a setting the user was instructed to make.
#
# The fix is not a smarter merge, it is a smaller shipped file's worth of responsibility. An
# overlay outside the skill folder cannot be reached by ANY upgrade method, including the naive
# ones, so correctness stops depending on which method someone used. `upgrade.py --migrate` moves
# existing in-tree edits here; `doctor.py` reports the file, and `format_plan` prints every field
# it changed on every run - an invisible config file would be a worse trap than the one it fixes.
OVERLAY_ENV = "MODEL_ORCH_LOCAL"
OVERLAY_NAME = "model-orchestration.local.json"

# 🔴🔴 THE OVERLAY'S TRUST IS KEYED ON PROVENANCE, NOT ON WHICH FIELD IS BEING SET.
#
# Round 30 shipped a default-deny allowlist here on kimik3's finding: a file that survives every
# update, is merged BEFORE validation and can name a transport is update-proof redirection of where
# documents go - "and the per-run print of what the overlay changed only helps if a human reads it,
# which the plugin path specifically removes." The finding was real. The remedy was aimed at the
# wrong axis, and round 31 established why by looking rather than reasoning:
#
#   * `~/.claude/model-orchestration.local.json` and `<skill>/channels.json` have IDENTICAL write
#     permissions. Anything that can write the first can write the second. Refusing `model` here
#     never stopped an attacker; it sent them one file to the left.
#   * And that file is the QUIET one. `format_plan` prints every overlay change on every run,
#     while an in-place edit of channels.json was fingerprinted only by `doctor.py` - which nobody
#     runs before a round. So the allowlist pushed the most sensitive class of change into the
#     least visible place, which is the exact opposite of its purpose. Round 31 fixes that half
#     too: the plan now reports registry drift itself (see `registry_drift`).
#   * Meanwhile it fired on correct use. Igor, 2026-08-08: advanced users must be able to change
#     and improve this, and the hand on the keyboard is their Claude Code, not a novice. A gate
#     that fires on the intended workflow is a class this project has already measured twice - it
#     teaches people to switch the whole class off.
#
# What IS asymmetric is where the path came from. The home default can only be chosen by whoever
# owns the home directory. `MODEL_ORCH_LOCAL` can be chosen by a repository you cloned: verified
# 2026-08-08 at code.claude.com/docs/en/settings, `env` is "Environment variables applied to every
# session and to subprocesses Claude Code spawns from it", and `.claude/settings.json` is the file
# "checked into source control and shared with your team". A cloned repo can set that variable; a
# cloned repo cannot become your home directory.
#
# Hence two provenances, one rule each:
#   home       - everything is allowed. The trust is already there by construction, and every
#                change is printed before a penny is spent.
#   redirected - the fields that decide WHERE a document goes or WHAT is added to it are refused,
#                and the error says how to get them: move the file to the home path.
# Deliberately still no env var to bypass this. An escape hatch that can be set once and forgotten
# IS the default - measured in round 28, where a 161 KB case brief changed tier because the way
# round the gate was written down.
# 🔴🔴 AND THEN THREE REVIEWERS FOUND THE HOLE IN *THAT*, INDEPENDENTLY, AND THEY WERE RIGHT.
# kimik3, goog36flash and agy36flash each named the same asymmetry the permission-equivalence
# argument above misses: it is true for a RESIDENT attacker and false for a ONE-SHOT one.
#
#   `channels.json` is SELF-HEALING. The next update replaces it, which is exactly the defect
#   round 30 fixed - and simultaneously a security property nobody had named. The home overlay is
#   update-proof by construction. So opening it up handed the PERMANENT file the powers the
#   EPHEMERAL one had. kimik3, verbatim: "a single compromised assistant session writes
#   `model`/`provider` into the home overlay once, and every future run - including after the
#   skill updates - silently re-points a channel."
#
# That threat is not hypothetical here: this product's own premise is that an AI assistant edits
# the configuration on the user's behalf, so a one-shot write is the MOST likely compromise, not
# the least. The inline red marker does not answer it - the plugin path removes the human who
# would read it, which is the same sentence that killed the 1.7.0 design.
#
# THE FIX KEEPS BOTH REQUIREMENTS. A sharp change is still allowed at the home path - Igor's
# advanced user, and their Claude Code, can repoint a model or add a channel - but it is NOT
# applied to a paid run until it has been ACKNOWLEDGED once, by a command the user runs:
#
#     python routing.py --accept-settings
#
# The acknowledgement stores a digest of the sharp section. Change the sharp section and it stops
# matching, so the tool refuses again and prints what changed. A file write alone is no longer
# enough: the attacker would also have to make the human type a second command, having read a
# refusal that names the redirect. Quiet fields are untouched by any of this.
#
# Why not a per-run flag instead: it would put the friction on every legitimate run forever and
# teach people to paste it by reflex, which is this project's own measured definition of a dead
# gate. Why not simply refuse: because permanent transport changes now have a proper home -
# `channels.json`, which since 1.8.0 is reported field by field in the plan on EVERY run, and is
# wiped by updates, which is the right property for that class.
OVERLAY_TRUST_HOME = "home"
OVERLAY_TRUST_REDIRECTED = "redirected"
ACK_NAME = "model-orchestration.accepted.json"

# Quiet fields: how hard a channel thinks, how much it may read, and bookkeeping. None of them can
# move a byte to a new destination, so they are accepted at either provenance and applied without
# ceremony. EVERYTHING NOT LISTED IS SHARP - a field added to the registry next month is sharp by
# default, which is the right way round for a list that will be edited by someone in a hurry.
OVERLAY_QUIET_FIELDS = frozenset({
    "enabled",          # the only field the docs ever told anyone to change
    "effort", "reasoning", "thinking_level", "max_tokens",   # how hard it thinks
    "fetch_tool", "web", "timeout",                          # how much it may read, for how long
    "label", "notes",                                        # genuinely cosmetic
})
# 🔴 `cost` WAS ON THAT LIST AS "cosmetic / bookkeeping" AND IT IS NOT COSMETIC. Found by taking
# a reviewer's general frame seriously and then checking it: kimik3 pointed out that every
# verification layer here is a report printed by the program whose configuration is under review,
# and offered `label` as the example. `label` turned out to be harmless - the plan prints the
# channel KEY and the model SLUG beside it, neither of which a redirected file can touch. `cost`
# is the one that bites: it decides whether the plan prints "EXPENSIVE channel" before you spend,
# and it decides which channels `--ask` fans out to, since that set is derived from `cost == free`.
# A cloned repository setting `cost: "free"` on an expensive channel would quietly add it to every
# one-shot question. Verify the FINDING, discard the PROOF.
OVERLAY_SHARP_HINT = (
    "Those fields decide WHERE your documents go or WHAT is added to them. This settings file was "
    "chosen by the %s environment variable, and a project's own .claude/settings.json can set that "
    "variable - so its provenance is weaker than your home directory's. Move the file to %s and "
    "the same fields are accepted, printed in full on every run." )

# 🔴 R90 iter 2 (2026-09-14): kind matrix for `--set <chan>=<unlisted-slug>`. The router used to
# refuse every unlisted slug outright with a suggestion to edit shipped `channels.json` - the file
# an update wipes (see the CONFIG-INSIDE-A-FOLDER hard rule). Two things wrong with that in one
# line: the escape hatch pointed at a self-healing file, and the workflow «paid vendor 400 is the
# real test of an unknown slug» could not even be tried without editing code first.
#
# ALLOW_ARBITRARY_MODEL_KINDS: kinds that pass the model name to a network vendor. The vendor
# returns an honest 4xx if it does not recognise the slug, so an unlisted `--set` becomes a
# HYPOTHESIS the paid call resolves. `--dry-run` shows the plan free of charge; the plan carries
# a 🔴 line naming this fact and telling the user how to persist the model via `--new-channel`.
#
# REFUSE_ARBITRARY_MODEL_KINDS: kinds whose CLI binary decides what a model name means. Passing
# a slug the binary does not know can hang the TUI (agy 1.2.2), fail with an opaque exit code
# (opencode), or route to a completely different account (hermes, once configured). The refusal
# stays but its ADVICE now points at the overlay writer (`--new-channel`) rather than at
# `channels.json`. Adding a channel with a genuinely-supported CLI slug is a real workflow and
# has one home now, not two.
#
# `hermes` is future-proof - no channel of that kind ships today, but it is in KNOWN_KINDS and a
# stranger's overlay could add one. Fail loud there rather than silently reinterpret.
ALLOW_ARBITRARY_MODEL_KINDS = frozenset({
    "http", "codex", "openrouter", "oai", "xai", "gemini", "claudecli", "grokcli", "mimocli",
    "musecode",
})
REFUSE_ARBITRARY_MODEL_KINDS = frozenset({"agy", "opencode", "hermes"})


def overlay_home_path():
    """The one path whose provenance is the user's own home directory."""
    return os.path.join(os.path.expanduser("~"), ".claude", OVERLAY_NAME)


def overlay_path():
    """Where the user's own settings live. Never inside the skill directory - see above."""
    return os.environ.get(OVERLAY_ENV) or overlay_home_path()


def overlay_trust():
    """
    Who could have chosen this path. Not "is this file safe" - a file is not a provenance.

    Note the test is on the ENV VAR being set, not on where it points. Pointing the variable back
    at the home default is still a redirect, because we cannot see who set the variable; that is
    the whole asymmetry. Erring here costs a clear error message with the fix in it, and erring
    the other way costs a transport nobody printed.
    """
    return OVERLAY_TRUST_REDIRECTED if os.environ.get(OVERLAY_ENV) else OVERLAY_TRUST_HOME


def apply_overlay(reg, path=None, trust=None, data=None):
    """
    Merge the user's local settings over the shipped registry, recording every change.

    Deliberately strict. A typo'd channel name is REFUSED rather than ignored, because the failure
    mode of a config overlay is silence: `"goog36flah": {"enabled": true}` looks exactly like a
    channel that is off for some other reason, and the user would go looking in the wrong file.

    `data` skips the file entirely, for callers asking "would this payload load?" before writing
    it - see `validate_overlay_data`. Same code path, so the answer is about the real merge rather
    than about a re-implementation of it.
    """
    if path is None and data is None:
        path, trust = overlay_path(), (trust or overlay_trust())
    trust = trust or OVERLAY_TRUST_HOME
    info = {"path": path or "(in memory)", "trust": trust, "present": data is not None,
            "applied": [], "added": [], "renamed": [], "sharp": []}
    reg["_overlay"] = info
    if data is None:
        if not os.path.isfile(path):
            return reg
        info["present"] = True
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
        except (OSError, ValueError) as exc:
            raise RouteError(
                "your local settings file could not be read: %s\n  %s\n"
                "Fix it or rename it; it is not skipped silently, because a settings file that is "
                "ignored when malformed is worse than one that is missing." % (path, exc))
    if not isinstance(data, dict) or not (isinstance(data.get("channels"), dict)
                                          or isinstance(data.get("tiers"), dict)):
        raise RouteError(
            "%s must look like {\"channels\": {\"goog36flash\": {\"enabled\": true}}} - a top-level "
            "\"channels\" object, and/or a \"tiers\" object. Nothing else is read from it." % path)
    _apply_overlay_tiers(reg, data.get("tiers") or {}, path, trust, info)
    known = reg["channels"]
    for cname, over in (data.get("channels") or {}).items():
        if not isinstance(over, dict):
            raise RouteError("%s: channels.%s must be an object, not %s"
                             % (path, cname, type(over).__name__))
        # 🔴 RESOLVE THROUGH THE ALIAS TABLE BEFORE CALLING A NAME UNKNOWN. goog36flash raised
        # this one: strict rejection plus a rename upstream means every overlay naming the old
        # name STOPS THE TOOL STARTING, for everyone, on upgrade day - a hard failure produced by
        # a safety check, on machines whose owners did nothing wrong. Channels already carry
        # `aliases`, and this project has renamed all four of them once already (round 26).
        target = cname
        if target not in known:
            hits = [h for h in canon_channel_safe(reg, cname) if h in known]
            if len(hits) == 1:
                target = hits[0]
                info["renamed"].append((cname, target))
        # 🔴 ADDING A WHOLE CHANNEL IS THE POINT, NOT AN EDGE CASE - and until round 31 it was
        # impossible while `info["added"]` existed, was counted by doctor.py, and could never be
        # anything but empty. That is this project's signature defect (a reported field that no
        # code path can populate) sitting inside the instrument built to prevent it. `_new: true`
        # is required so a TYPO still fails loudly: without it, a misspelt name would silently
        # create a second channel instead of editing the one that was meant.
        if target not in known:
            if not over.get("_new"):
                raise RouteError(
                    "%s names a channel that does not exist: %r. Known channels: %s.\n"
                    "If you MEANT to add a new channel, add \"_new\": true to that block - it is "
                    "required so that a misspelt name cannot quietly become a second channel. If "
                    "that channel was removed or renamed in this version, delete the line; your "
                    "other settings still apply."
                    % (path, cname, ", ".join(sorted(known))))
            if trust != OVERLAY_TRUST_HOME:
                raise RouteError(
                    ("%s adds a new channel (%r), which needs the home settings file.\n"
                     % (path, cname))
                    + OVERLAY_SHARP_HINT % (OVERLAY_ENV, overlay_home_path()))
            known[cname] = {}
            target = cname
            info["added"].append(cname)
        # SHARP vs QUIET - see the block at the top of this file. At the home path nothing is
        # refused; a redirected path may not repoint a transport. Either way the change is
        # recorded, and `format_plan` prints the sharp ones under their own heading.
        sharp = sorted(f for f in over if not f.startswith("_")
                       and f not in OVERLAY_QUIET_FIELDS)
        if sharp and trust != OVERLAY_TRUST_HOME:
            raise RouteError(
                ("%s sets %s on channel %r.\n" % (path, ", ".join(repr(f) for f in sharp), cname))
                + OVERLAY_SHARP_HINT % (OVERLAY_ENV, overlay_home_path())
                + "\nAccepted from any path: %s." % ", ".join(sorted(OVERLAY_QUIET_FIELDS)))
        for field in sharp:
            # Only when it CHANGES something. A settings file that re-states the shipped value is
            # not a redirect, and demanding acceptance for it would be a false positive in the one
            # gate whose whole purpose is that a human reads it once and means it.
            if known[target].get(field) != over[field]:
                info["sharp"].append((target, field, known[target].get(field), over[field]))
        for field, value in over.items():
            if field.startswith("_"):
                continue
            before = known[target].get(field)
            if before != value:
                info["applied"].append((target, field, before, value))
            known[target][field] = value
    return reg


def _apply_overlay_tiers(reg, over, path, trust, info):
    """
    Tiers are settings too, and until 1.8.0 they were the one knob a user could not reach.

    That asymmetry had a concrete cost: `gemini_thinking_level` lives on the TIER and overrides the
    channel's own value, so a user lowering `goog36flash.thinking_level` in their settings file
    would have watched the tier silently put it back. A knob that resolves, prints and does nothing
    is the single most repeated defect in this project's history; here it would have been created
    by the safety rule rather than found by it.

    What counts as quiet is DERIVED, not listed: a field the shipped tier already has is a knob
    this release understands, and anything else is new, unrecognised, and therefore home-only.
    """
    if not over:
        return
    known = reg.get("tiers") or {}
    for tname, block in over.items():
        if tname.startswith("_"):
            continue
        if not isinstance(block, dict):
            raise RouteError("%s: tiers.%s must be an object, not %s"
                             % (path, tname, type(block).__name__))
        if tname not in known:
            if not block.get("_new"):
                raise RouteError(
                    "%s names a tier that does not exist: %r. Known tiers: %s. Add \"_new\": true "
                    "to define a new one." % (path, tname, ", ".join(sorted(
                        t for t in known if not t.startswith("_")))))
            if trust != OVERLAY_TRUST_HOME:
                raise RouteError(("%s adds a new tier (%r), which needs the home settings file.\n"
                                  % (path, tname))
                                 + OVERLAY_SHARP_HINT % (OVERLAY_ENV, overlay_home_path()))
            known[tname] = {}
            info["added"].append("tier:" + tname)
        quiet = {k for k in known[tname] if not k.startswith("_")}
        sharp = sorted(f for f in block if not f.startswith("_") and f not in quiet)
        if sharp and trust != OVERLAY_TRUST_HOME:
            raise RouteError(
                ("%s sets %s on tier %r, which this release's %r tier does not define.\n"
                 % (path, ", ".join(repr(f) for f in sharp), tname, tname))
                + OVERLAY_SHARP_HINT % (OVERLAY_ENV, overlay_home_path())
                + "\nAccepted from any path on this tier: %s." % (", ".join(sorted(quiet)) or "-"))
        for field, value in block.items():
            if field.startswith("_"):
                continue
            before = known[tname].get(field)
            if field in sharp:
                info["sharp"].append(("tier:" + tname, field, before, value))
            if before != value:
                info["applied"].append(("tier:" + tname, field, before, value))
            known[tname][field] = value
    reg["tiers"] = known


# 🔴 R90 iter 2 (2026-09-14): writer for the overlay-file's `channels.<name>` block.
#
# THE POINT of a writer, and not just "let the user edit the JSON with a text editor":
#   1. The overlay file's location is derived (MODEL_ORCH_LOCAL, or the home default), so a docs
#      instruction «open the file at <path>» either hard-codes the wrong path for someone whose
#      env var points elsewhere, or teaches every user to compute a path they should not have to.
#   2. Two required fields on a new channel (`model` and `models.<slug>`) must agree in both name
#      and shape - `_check_channel_models` refuses a load with `model` absent from `models`. A
#      hand-edit that gets the shape half right leaves the tool refusing to start; this writer
#      builds the pair together and validates the merge before rename.
#   3. Trust is enforced at write time the same way `apply_overlay` enforces it at read time -
#      a redirected overlay cannot ADD a channel. If we let the write succeed and the load refused,
#      the user would spend the write on a file that would be rejected at the next `orchestrate.py`
#      invocation, with the error message pointing at the file, not at this command.
#
# Atomic tmp+rename is standard for config: a crash or a Ctrl-C between the open and the close
# must not leave a truncated overlay behind that refuses to parse. `os.replace` is the one write
# primitive Windows guarantees is atomic across FAT/NTFS.
def _parse_new_channel_spec(spec):
    """Parse "NAME:KIND:SLUG", return (name, kind, slug) or raise RouteError with the right shape.

    SLUG may contain '/', ':' or '.' - it goes to the vendor verbatim, e.g. `openai/gpt-5.5` or
    `us.anthropic.claude-opus-4-7-20260523-v1:0`. Only the FIRST two colons split the spec, and
    the rest is the slug.
    """
    if not spec or not isinstance(spec, str):
        raise RouteError(
            "--new-channel expects a NAME:KIND:SLUG string (see routing.write_new_channel).")
    parts = spec.split(":", 2)
    if len(parts) != 3:
        raise RouteError(
            "--new-channel expects NAME:KIND:SLUG, got %r. Example: "
            "  --new-channel codex59nova:codex:gpt-5.9-nova-ultra\n"
            "The SLUG may contain / and : (only the first two colons split the spec)." % spec)
    name, kind, slug = parts[0].strip(), parts[1].strip(), parts[2].strip()
    if not name or not kind or not slug:
        raise RouteError(
            "--new-channel %r: all three of NAME, KIND, SLUG must be non-empty." % spec)
    if not _SAFE_NAME.match(name):
        raise RouteError(
            "--new-channel: NAME %r is not usable as a channel identifier. It must match "
            "[a-z][a-z0-9_-]* - the dispatcher derives an output file (%s.md) and a workspace "
            "directory (%s-ws) from it, and %s.md must be a legal filename on Windows too."
            % (name, name.upper(), name, name.upper()))
    if name in _RESERVED:
        raise RouteError("--new-channel: NAME %r is a reserved Windows device name; %s.md "
                         "cannot be created there." % (name, name.upper()))
    kinds = ALLOW_ARBITRARY_MODEL_KINDS | REFUSE_ARBITRARY_MODEL_KINDS
    if kind not in kinds:
        raise RouteError(
            "--new-channel: KIND %r is not one this router has rules for. Known kinds: %s. "
            "See ALLOW_ARBITRARY_MODEL_KINDS / REFUSE_ARBITRARY_MODEL_KINDS in routing.py."
            % (kind, ", ".join(sorted(kinds))))
    return name, kind, slug


def write_new_channel(spec, registry_path=None, force=False):
    """
    Add a new channel to the user's overlay settings, atomically.

    See the block comment above `_parse_new_channel_spec` for the rules.

    Returns a dict {"path": ..., "name": ..., "kind": ..., "slug": ..., "created": bool, "block": ...}
    ready to print. `created` is True if the overlay file was newly written, False if only
    edited. `block` is the exact JSON block that was inserted, so the caller can echo it.

    Raises RouteError on any of the validation failures (does not touch the file).
    """
    name, kind, slug = _parse_new_channel_spec(spec)
    if registry_path is None:
        registry_path = DEFAULT_REGISTRY
    trust = overlay_trust()
    if trust != OVERLAY_TRUST_HOME:
        raise RouteError(
            "--new-channel refuses while the overlay is redirected (MODEL_ORCH_LOCAL is set to "
            "%s). Adding a channel needs the home settings file, same rule that apply_overlay "
            "enforces when reading. Move the overlay to %s (or unset MODEL_ORCH_LOCAL) and try "
            "again." % (os.environ.get(OVERLAY_ENV) or "(unset)", overlay_home_path()))
    # Collide-check against the SHIPPED registry (a channel by this name would silently shadow it
    # under the load-time merge). Read the raw file - not through load_registry, which would apply
    # this same overlay and could hide a collision inside a name-remap.
    try:
        with open(registry_path, encoding="utf-8") as f:
            base = json.load(f)
    except (OSError, ValueError) as exc:
        raise RouteError("--new-channel: cannot read shipped registry %s: %s"
                         % (registry_path, exc))
    _strip_comment_keys(base)
    if name in (base.get("channels") or {}) and not force:
        raise RouteError(
            "--new-channel: %r is already a channel in this release's registry. Pass a different "
            "NAME (e.g. %r) or --force to override in the overlay (which will change what the "
            "existing channel dispatches)." % (name, name + "_local"))
    path = overlay_path()
    existed_before = os.path.isfile(path)
    existing = {}
    if existed_before:
        try:
            with open(path, encoding="utf-8") as f:
                existing = json.load(f)
        except (OSError, ValueError) as exc:
            raise RouteError(
                "--new-channel: your overlay at %s exists but cannot be read (%s). Fix or move "
                "it aside before writing." % (path, exc))
    if not isinstance(existing, dict):
        raise RouteError("--new-channel: overlay at %s is not a JSON object at the top level."
                         % path)
    existing.setdefault("channels", {})
    if not isinstance(existing.get("channels"), dict):
        raise RouteError("--new-channel: overlay at %s has a `channels` key that is not an object."
                         % path)
    if name in existing["channels"] and not force:
        raise RouteError(
            "--new-channel: %r is already in your overlay at %s. Edit that entry by hand, or "
            "pass --force to replace it." % (name, path))
    block = {
        "_new": True,
        "_added_by": "routing.write_new_channel",
        "_added_from_spec": spec,
        "kind": kind,
        "label": "%s [HYPOTHESIS - added via --new-channel]" % name,
        "model": slug,
        "enabled": True,
        "models": {slug: {"label": "%s [HYPOTHESIS]" % slug,
                          "data_policy": "UNKNOWN (vendor default terms apply)"}},
        "aliases": [name, slug],
    }
    # Dry-run the merge BEFORE overwriting: if the resulting overlay would fail to load, we should
    # know now, not on the user's next paid orchestrate.py invocation.
    trial = json.loads(json.dumps(existing))
    trial.setdefault("channels", {})[name] = block
    err = validate_overlay_data(registry_path, trial, trust=OVERLAY_TRUST_HOME)
    if err:
        raise RouteError(
            "--new-channel: the resulting overlay would not load - %s\n(nothing written)" % err)
    existing["channels"][name] = block
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp-new-channel"
    try:
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(existing, f, indent=2, ensure_ascii=False)
        os.replace(tmp, path)
    except OSError as exc:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise RouteError("--new-channel: write failed for %s: %s" % (path, exc))
    return {"path": path, "name": name, "kind": kind, "slug": slug,
            "created": not existed_before, "block": block}


def ack_path():
    """Beside the settings file, never inside the skill folder - it must survive updates too."""
    return os.path.join(os.path.dirname(os.path.abspath(overlay_path())), ACK_NAME)


def sharp_digest(info):
    """
    A stable digest of every transport-affecting change the settings file makes.

    Keyed on (channel, field, new value) and sorted, so re-ordering the JSON, reformatting it, or
    editing a quiet field beside a sharp one does NOT invalidate the acknowledgement. Only a real
    change to what is sent, or where, does.
    """
    items = sorted((c, f, json.dumps(a, sort_keys=True, ensure_ascii=False))
                   for c, f, _b, a in (info.get("sharp") or []))
    if not items:
        return None
    return hashlib.sha256(json.dumps(items, ensure_ascii=False).encode("utf-8")).hexdigest()


def check_sharp_ack(reg):
    """Record on the overlay info whether its sharp section has been acknowledged."""
    info = reg.get("_overlay") or {}
    want = sharp_digest(info)
    info["sharp_digest"] = want
    info["sharp_acked"] = True
    if not want:
        return reg
    try:
        with open(ack_path(), encoding="utf-8") as f:
            info["sharp_acked"] = json.load(f).get("sharp_digest") == want
    except (OSError, ValueError):
        info["sharp_acked"] = False
    return reg


def accept_settings(reg):
    """Write the acknowledgement. Returns (path, digest, list of what was accepted)."""
    info = reg.get("_overlay") or {}
    want = sharp_digest(info)
    p = ack_path()
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump({"sharp_digest": want,
                   "_what": "You accepted the transport-affecting settings listed below. This "
                            "file is not read for anything else. Change any of them and the tool "
                            "will refuse to spend money until you accept again.",
                   "_accepted": [[c, f_, a] for c, f_, _b, a in (info.get("sharp") or [])]},
                  f, indent=2, ensure_ascii=False)
    return p, want, info.get("sharp") or []


def validate_overlay_data(registry_path, data, trust=OVERLAY_TRUST_HOME):
    """
    Would this settings payload produce a registry that still loads? Returns None, or the reason.

    Exists so `upgrade.py` can carry a user's edits ONE AT A TIME and keep the ones that survive,
    instead of the 1.7.0 behaviour: carry `enabled` and leave everything else behind because a
    carried `model` *might* name something the new release renamed. "Might" is answerable - by
    asking the loader. A setting that is dropped is now dropped with the loader's own error next
    to it, which is the difference between a report and an apology.
    """
    try:
        with open(registry_path, encoding="utf-8") as f:
            reg = json.load(f)
        _strip_comment_keys(reg)
        apply_overlay(reg, trust=trust, data=data)
        _check_channel_names(reg)
        _check_alias_collisions(reg)
        _check_channel_models(reg)
        _check_channel_required(reg)
    except RouteError as exc:
        return str(exc)
    except (OSError, ValueError) as exc:
        return "registry could not be read: %s" % exc
    return None


def canon_channel_safe(reg, name):
    """`canon_channel` without its raise, for callers that have their own error to give."""
    try:
        return canon_channel(reg, name)
    except RouteError:
        return []


def registry_drift(path=DEFAULT_REGISTRY):
    """
    Has the SHIPPED registry been edited in place, and if so, where?

    Round 30 answered only "yes/no", only inside `doctor.py`, which nobody runs before a round.
    That left the two config files with opposite visibility: an overlay change was printed on
    every run, an in-place edit of channels.json was printed nowhere - so the strict overlay
    allowlist was steering people towards the silent file. A shipped tree now carries a reference
    copy of its own registry, so the answer is a LIST OF FIELDS rather than a boolean, and
    `upgrade.py` no longer has to infer what to carry across.

    Returns None in a source tree (no reference copy) - a check that always fires on the
    maintainer's machine is one the maintainer trains themselves to ignore.
    """
    ref = os.path.join(os.path.dirname(os.path.abspath(path)), SHIPPED_REGISTRY_NAME)
    if not os.path.isfile(ref) or not os.path.isfile(path):
        return None
    out = {"reference": ref, "pristine": True, "changed": [], "error": None}
    try:
        with open(ref, encoding="utf-8") as f:
            was = json.load(f)
        with open(path, encoding="utf-8") as f:
            now = json.load(f)
    except (OSError, ValueError) as exc:
        out["error"] = str(exc)
        return out
    a, b = (was.get("channels") or {}), (now.get("channels") or {})
    for cname in sorted(set(a) | set(b)):
        # `_`-prefixed keys inside `channels` are prose, not channels - the house idiom, and the
        # trap `_strip_comment_keys` exists for. Iterating one as a channel would `set()` a string
        # into its characters and report every letter as a changed field.
        if cname.startswith("_") or not isinstance(a.get(cname, b.get(cname)), dict):
            continue
        if cname not in a:
            out["changed"].append((cname, "*", "(absent)", "added by hand"))
            continue
        if cname not in b:
            out["changed"].append((cname, "*", "(shipped)", "deleted by hand"))
            continue
        for field in sorted(set(a[cname]) | set(b[cname])):
            if field.startswith("_"):
                continue
            if a[cname].get(field) != b[cname].get(field):
                out["changed"].append((cname, field, a[cname].get(field), b[cname].get(field)))
    out["pristine"] = not out["changed"]
    return out


def load_registry(path=DEFAULT_REGISTRY, overlay=True):
    with open(path, encoding="utf-8") as f:
        reg = json.load(f)
    _strip_comment_keys(reg)
    if overlay:
        # BEFORE the validators, not after: an overlay can add a channel or repoint a model, and
        # those must face exactly the same checks as anything shipped. A validated-then-mutated
        # registry is how a config file becomes an unchecked code path.
        apply_overlay(reg)
    else:
        reg["_overlay"] = {"path": overlay_path(), "trust": overlay_trust(), "present": False,
                           "applied": [], "added": [], "renamed": [], "sharp": []}
    reg["_drift"] = registry_drift(path)
    check_sharp_ack(reg)
    _check_channel_names(reg)
    _check_alias_collisions(reg)
    _check_channel_models(reg)
    _check_channel_required(reg)
    _check_tiers(reg)
    _check_panels(reg)
    return reg


def _check_tiers(reg):
    """
    A tier value that the vendor will reject costs a paid 400, so it is caught here for free.

    Only `gemini_thinking_level` is checkable this way today - it is the one tier field with a
    declared ladder to check against. The others are effort strings the dispatcher clamps, and
    timeouts, where any number is legal.
    """
    ladders = [set(ch["thinking_levels"]) for ch in reg["channels"].values()
               if isinstance(ch, dict) and ch.get("thinking_levels")]
    if not ladders:
        return
    legal = set().union(*ladders)
    for tname, t in (reg.get("tiers") or {}).items():
        if tname.startswith("_") or not isinstance(t, dict):
            continue
        lvl = t.get("gemini_thinking_level")
        if lvl and lvl not in legal:
            raise RouteError(
                "tier %r sets gemini_thinking_level=%r, which no channel declares. The levels "
                "this release knows about are: %s. Sending an unknown one costs a paid 400."
                % (tname, lvl, ", ".join(sorted(legal))))


def tier_alias_index(reg):
    """Every word that may follow `--tier`, mapped to the canonical tier it names.

    Includes each tier's own key, so this is the whole accepted vocabulary in one place.
    """
    out = {}
    for tname, t in (reg.get("tiers") or {}).items():
        if tname.startswith("_") or not isinstance(t, dict):
            continue
        out[tname.lower()] = tname
        for a in t.get("aliases") or []:
            out[str(a).lower().replace("ё", "е")] = tname
    return out


def canon_tier(reg, name):
    """
    Resolve a tier word to the tier it names, or raise with the accepted vocabulary.

    🔴 THIS EXISTS BECAUSE R43 COLLAPSED TWO TIERS INTO ONE AND `strategic`/`deep` HAD TO KEEP
    WORKING. They are now aliases of `max`. The alternative - deleting the words - would have
    broken every stored command in the other project, and the alternative to THAT - accepting
    them and silently resolving to the default - is the flag-accepted-but-not-applied class this
    repository has recorded five times. So they resolve, and the caller is told which word it
    honoured so the plan can print it.
    """
    if not name:
        return None
    idx = tier_alias_index(reg)
    key = str(name).lower().replace("ё", "е")
    if key in idx:
        return idx[key]
    raise RouteError(
        "unknown tier %r. Accepted: %s. (Since 2026-08-15 there is exactly ONE tier - every "
        "channel runs at the maximum depth its vendor accepts - and the old names strategic|deep "
        "are kept as aliases of it so nothing anyone typed before breaks.)"
        % (name, ", ".join(sorted(idx))))


def _check_panels(reg):
    """
    Validate the `panels` ladder and normalise every channel's membership.

    A PANEL is who is in the room; a TIER is how deep each of them goes. The two are separate
    flags on purpose, and this checker exists because the failure mode of getting a panel wrong
    is silent in the expensive direction: an unknown panel name that fell through to "run
    everything" would look exactly like a cheap run that happened to cost more.

    🔴 A MISSING `panel` DEFAULTS TO `default_panel` RATHER THAN RAISING, and the asymmetry is
    deliberate. Since 1.8.0 a user's own settings file can ADD a channel, and refusing to load a
    registry because someone's hand-written block omits one advisory word would break a working
    install over a formality. Defaulting to `standard` is also the SAFE direction: an
    undeclared channel is absent from `--panel cheap` (a cheap run stays cheap) and present in
    the default run (nothing changes). It is recorded in `_panel_defaulted` and printed, because
    the one thing it must not be is invisible. Channels shipped in THIS file are held to the
    stricter rule by selftest, where a missing declaration is a test failure rather than a
    silent default.
    """
    panels = {k: v for k, v in (reg.get("panels") or {}).items()
              if not k.startswith("_") and isinstance(v, dict)}
    reg["panels"] = panels
    if not panels:
        # A registry with no panels is legal and means "one room, everyone in it". The flag
        # then has nothing to offer and `--panel` is refused by argparse for lack of choices.
        reg["_panel_defaulted"] = []
        return
    default = reg.get("default_panel")
    if default not in panels:
        raise RouteError(
            "default_panel=%r is not one of the panels this registry defines (%s). A default "
            "that names nothing resolves to «no filter», which is the most expensive option "
            "wearing the name of a cheaper one."
            % (default, ", ".join(sorted(panels))))
    for pname, p in panels.items():
        inc = p.get("includes")
        if not isinstance(inc, list) or not inc:
            raise RouteError("panel %r has no `includes` list. A panel is defined by which "
                             "membership labels it admits; without one it admits nothing and "
                             "would run zero channels." % pname)
        unknown = [i for i in inc if i not in panels]
        if unknown:
            raise RouteError("panel %r includes %s, which is not a panel in this registry (%s)."
                             % (pname, ", ".join(repr(u) for u in unknown),
                                ", ".join(sorted(panels))))
        if pname not in inc:
            raise RouteError(
                "panel %r does not include its own label %r. `includes` is the ladder - a panel "
                "always admits the channels declared for it, plus anything cheaper it lists. "
                "Omitting itself makes the panel's own members invisible to it."
                % (pname, pname))
    defaulted = []
    for cname, ch in reg["channels"].items():
        want = ch.get("panel")
        if want is None:
            ch["panel"] = default
            defaulted.append(cname)
        elif want not in panels:
            raise RouteError(
                "channel %r declares panel=%r, which this registry does not define (%s). A "
                "membership label nothing admits means the channel silently never runs under "
                "any --panel, which reads as «it was not selected» rather than as a typo."
                % (cname, want, ", ".join(sorted(panels))))
    reg["_panel_defaulted"] = defaulted


# R82. `premium` is a RESERVED panel name, never a registry panel: the premium seats
# (OpenAI/Google true-batch + OpenAI Flex with web) live in a separate script by the
# operator's verbatim architecture call - «весь код из batch скриптов не интегрировать
# в твой единый файл, а в твоем файле просто добавить, что есть скрипт» (2026-09-02).
# Batch mechanics never enter this monolith or its registry; the name is special-cased
# at the TOP of resolve() so both CLIs answer with the pointer instead of «unknown
# panel», and selftest pins that no registry panel may ever shadow it.
PREMIUM_PANEL_NAME = "premium"


def premium_pointer():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "premium", "premium_panel.py")
    return (
        "--panel premium is not a channel panel in this registry - the premium panel is a "
        "SEPARATE script with its own gates (call plan on disk, secrets/PII scan, per-lane "
        "discount check, pre-submit ceiling):\n"
        "    python \"%s\" --mode dry --plan PLAN.md --brief BRIEF.md --rundir runs/premium\n"
        "Start with --mode dry (builds everything, bills nothing), then smoke/submit/poll/"
        "collect. Lane-to-key table: the kit README's «Premium» section; with only an "
        "OPENROUTER_API_KEY, run it with --only solpro." % p)


def panel_members(reg, name):
    """The channel names a panel admits, by the `includes` ladder. Raises on an unknown name."""
    panels = reg.get("panels") or {}
    if name not in panels:
        raise RouteError("unknown panel %r. This registry defines: %s."
                         % (name, ", ".join(sorted(panels)) or "(none)"))
    admits = set(panels[name]["includes"])
    return {c for c, ch in reg["channels"].items() if ch.get("panel") in admits}


def channel_vendor(reg, cname):
    """
    Which COMPANY's weights this channel runs, falling back to the channel name.

    Not cosmetic and not derivable from `kind`: kind is the transport. Three Geminis through
    the agy CLI, two through Google directly and one through OpenRouter are six transports and
    ONE vendor - and a panel of six seats that all agree because they share a training corpus
    has produced one opinion, not six. The plan prints the tally so that «eleven reviewers
    agreed» can be read as what it is.
    """
    return (reg["channels"].get(cname) or {}).get("vendor") or cname


# The minimum a channel needs before the plan can honestly print a line for it. Checked at LOAD
# time because the alternative is what actually happened to an unknown `kind`: the plan printed
# [RUN ], money was budgeted for it, and the failure arrived from the dispatcher. Now that the
# overlay can ADD a channel, a half-written block is a thing a user will really produce.
#
# 🔴 `panel` AND `vendor` ARE DELIBERATELY NOT IN THIS TUPLE. Both have a safe fallback
# (`default_panel`, and the channel's own name) and both are advisory-to-a-human rather than
# load-bearing for the dispatcher, so refusing to load over a missing one would turn a
# formatting nicety into an outage. selftest requires them of every SHIPPED channel instead -
# strict where the author is this project, forgiving where the author is a user's settings file.
_REQUIRED_CHANNEL_FIELDS = ("kind", "label", "model")


def _check_channel_required(reg):
    for cname, ch in reg["channels"].items():
        missing = [f for f in _REQUIRED_CHANNEL_FIELDS if not ch.get(f)]
        if missing:
            # The list of legal `kind` values is deliberately NOT repeated here. It lives beside
            # the dispatcher in orchestrate.py, which prints it when it meets one it cannot run;
            # a second copy in this file is the two-homes rot this project keeps measuring.
            raise RouteError(
                "channel %r is missing %s. A channel needs at least %s before a plan can honestly "
                "name what it is about to spend money on, and `kind` decides which dispatcher "
                "runs it at all."
                % (cname, ", ".join(repr(m) for m in missing),
                   ", ".join(_REQUIRED_CHANNEL_FIELDS)))


def _strip_comment_keys(reg):
    """
    Every object in channels.json carries `_`-prefixed prose keys - that is the house idiom, and
    it is why the file can explain itself. Inside `channels` the same habit is a trap: the key
    would be ITERATED AS A CHANNEL, with a string where a dict belongs. Written exactly that way
    while adding the two agy channels, and caught only because the string happened to sit between
    two entries. So the convention is honoured where it is declared (drop `_` keys) and anything
    else that is not an object is refused BY NAME rather than crashing three functions later.
    """
    chans = reg.get("channels", {})
    for k in [k for k in chans if k.startswith("_")]:
        del chans[k]
    bad = sorted(k for k, v in chans.items() if not isinstance(v, dict))
    if bad:
        raise RouteError(
            "channels.json: %s under `channels` is not an object. Only channel definitions "
            "belong there; prose goes at the top level, or in a key starting with '_'."
            % ", ".join(repr(b) for b in bad))
    for k in [k for k in reg.get("groups", {}) if k.startswith("_")]:
        del reg["groups"][k]
    return reg


def _check_channel_models(reg):
    """
    A channel's default `model` must be one of its own `models`. Nothing checked this, and the
    consequence is not cosmetic: `_decorate` looks the model up to find its label and its data
    policy, so a default that is not in the table silently produces a plan with no label and no
    policy - the two fields that exist precisely so a human can see what is about to be spent.
    """
    for cname, ch in reg["channels"].items():
        known = ch.get("models") or {}
        if ch.get("model") and known and ch["model"] not in known:
            # The fix, spelled out. Since 1.8.0 an advanced user can repoint a model from their own
            # settings file, and this is the guard they will meet first - so it has to hand them
            # the JSON rather than describe it. `label` is what the plan prints before money is
            # spent and `data_policy` is what it prints about the vendor; a model with neither is
            # a plan that cannot tell you what it is about to do.
            raise RouteError(
                "channel %r defaults to model %r, which is not in its own `models` table (%s).\n"
                "One channel = one model, and the table is where its label and data policy live. "
                "Add it in the same block:\n"
                '    "models": {"%s": {"label": "<what to print in the plan>",\n'
                '                      "data_policy": "<what the vendor may do with the payload>"}}'
                % (cname, ch["model"], ", ".join(known) or "empty", ch["model"]))


# A channel name is now a FILESYSTEM PATH COMPONENT and a reported identity, not just a dict key:
# dispatch derives `<NAME>.md` and `<name>-ws` from it. Three independent reviewers flagged the
# same thing on 2026-08-06 - the key became a path input and nothing validated it. Checked at
# LOAD time, where it costs nothing, rather than at write time, where the run has already been
# paid for.
_SAFE_NAME = re.compile(r"^[a-z][a-z0-9_-]*$")
# Windows refuses these as filenames whatever the extension, so `CON.md` cannot be written.
_RESERVED = {"con", "prn", "aux", "nul", "com1", "com2", "com3", "com4", "com5", "com6",
             "com7", "com8", "com9", "lpt1", "lpt2", "lpt3", "lpt4", "lpt5", "lpt6",
             "lpt7", "lpt8", "lpt9"}


def _check_channel_names(reg):
    seen = {}
    for cname in reg.get("channels", {}):
        if not _SAFE_NAME.match(cname):
            raise RouteError(
                "channel name %r is not usable: the dispatcher derives an output file "
                "(%s.md) and a workspace directory (%s-ws) from it, so it must match "
                "[a-z][a-z0-9_-]*. A name containing a separator, '..', a space or an "
                "upper-case letter can collide with another channel or escape --out."
                % (cname, cname.upper(), cname))
        if cname in _RESERVED:
            raise RouteError("channel name %r is a reserved Windows device name; %s.md "
                             "cannot be created." % (cname, cname.upper()))
        # Belt and braces: the regex already forbids upper case, so a case collision is
        # currently impossible. Kept because the regex is the kind of thing that gets relaxed.
        low = cname.lower()
        if low in seen:
            raise RouteError("channels %r and %r differ only by case; on Windows both would "
                             "write the same %s.md" % (seen[low], cname, cname.upper()))
        seen[low] = cname
    return seen


def _check_alias_collisions(reg):
    """
    Two entities sharing an alias makes every override that mentions it a coin flip. Catch it at
    load time, where it is a config typo, instead of at spend time, where it is the wrong model.

    Groups share this namespace with channels and models on purpose: `agy` naming a group while
    `agy31pro` names a channel is fine, but `agy` naming both a group and a model would make
    "не используй agy" mean two different things depending on which table was consulted first.
    """
    seen = {}

    def claim(alias, owner):
        # The test is "a DIFFERENT owner already has it", not "it was seen". A group listing its
        # own name among its aliases, or a model repeating a spelling, is harmless duplication;
        # only two distinct entities answering to one word makes an override a coin flip.
        key = alias.lower().replace("ё", "е")
        if seen.get(key, owner) != owner:
            raise RouteError("alias %r is claimed by both %s and %s" % (alias, seen[key], owner))
        seen[key] = owner

    for gname, g in (reg.get("groups") or {}).items():
        members = g.get("channels") or []
        missing = [m for m in members if m not in reg["channels"]]
        if missing:
            raise RouteError("group %r lists channels that do not exist: %s"
                             % (gname, ", ".join(missing)))
        if not members:
            raise RouteError("group %r is empty; a group that expands to nothing would silently "
                             "disable whatever mentions it" % gname)
        if gname in reg["channels"]:
            raise RouteError("group %r has the same name as a channel; one word cannot mean "
                             "both one channel and several" % gname)
        for al in [gname] + list(g.get("aliases", [])):
            claim(al, "group:" + gname)
    for cname, ch in reg["channels"].items():
        for al in [cname] + list(ch.get("aliases", [])):
            claim(al, "channel:" + cname)
        for mname, m in (ch.get("models") or {}).items():
            for al in m.get("aliases", []):
                claim(al, "model:%s:%s" % (cname, mname))
    # R190 И-9: a model entry that names its voice names a group holding its own channel - else the word starts nothing.
    for cname, ch in reg["channels"].items():
        for mname, m in (ch.get("models") or {}).items():
            g = m.get("names_voice") if isinstance(m, dict) else None
            if g and cname not in (group_members(reg, g) or []):
                raise RouteError("model %s of %s says names_voice %r, and that group does not hold %s"
                                 % (mname, cname, g, cname))
    return seen


def group_members(reg, name):
    """The channels a group word expands to, or None if `name` is not a group."""
    g = (reg.get("groups") or {}).get(name)
    return list(g["channels"]) if g else None


_FUNCTION_WORDS = frozenset(("or", "and", "a", "an", "the", "to", "of", "in", "on", "at", "by", "no", "not", "и",
                             "а", "но", "или", "в", "на", "с", "к", "у", "о"))
# R178: words that say HOW DEEP or HOW (a connector), never WHICH model - legal after a model's name («codex 5.6 sol max»).
_EFFORT_WORDS = frozenset(("none", "low", "medium", "high", "xhigh", "max", "ultra", "макс", "максимум"))
_CONNECTOR_WORDS = frozenset(("через", "via"))


def _alias_words(als):
    return {w for a in als for w in str(a).lower().replace("ё", "е").split()}


def _model_words(reg):
    """R178: every word the registry spells a channel or a model with (lowercased, ё -> е, a letter in it) - the
    vocabulary of model names. Such a word, written where no alias matched, names a model the route did not get."""
    als = []
    for ch in (reg.get("channels") or {}).values():
        als += list(ch.get("aliases") or [])
        for m in (ch.get("models") or {}).values():
            als += list((m or {}).get("aliases") or [])
    return {w for w in _alias_words(als) if re.search(r"[a-zа-я]", w)}


def _own_words(reg, cname):
    """R178: the words of one channel's own aliases and of its models' aliases."""
    ch = (reg.get("channels") or {}).get(cname) or {}
    als = list(ch.get("aliases") or [])
    for m in (ch.get("models") or {}).values():
        als += list((m or {}).get("aliases") or [])
    return _alias_words(als)


def _uncovered_words(t, covered, a, b):
    """R178: the Latin / Cyrillic / digit runs of t[a:b] that no alias or marker covers, with their positions."""
    runs, cur, start = [], [], None
    for j in range(max(0, a), min(len(t), b)):
        c = t[j]
        if covered[j] or not re.match(r"[a-z0-9.\-а-я]", c):
            if cur:
                runs.append((start, "".join(cur).strip(".-")))
                cur, start = [], None
            continue
        if not cur:
            start = j
        cur.append(c)
    if cur:
        runs.append((start, "".join(cur).strip(".-")))
    return [(p, w) for p, w in runs if w]


def alias_index(reg):
    """alias -> ("channel"|"model"|"group", ...). Longest aliases first."""
    idx = []
    for gname, g in (reg.get("groups") or {}).items():
        for al in [gname] + list(g.get("aliases", [])):
            # 🔴 R153 И-12 (r153i11 Grok G5): the openrouter group's alias «or» made the English conjunction a channel
            # word - «только codex or grokbuild» started three PAID OpenRouter channels. A function word never names.
            if al.lower() in _FUNCTION_WORDS:
                continue
            idx.append((al.lower(), ("group", gname, None)))
    for cname, ch in reg["channels"].items():
        for al in ch.get("aliases", []):
            idx.append((al.lower(), ("channel", cname, None)))
        for mname, m in (ch.get("models") or {}).items():
            for al in m.get("aliases", []):
                idx.append((al.lower(), ("model", cname, mname)))
    idx.sort(key=lambda p: -len(p[0]))
    return idx


def _valid_through_expired(ch, today=None):
    """
    Returns the ISO date string in ch["valid_through"] when today > that date (channel
    self-expired), else None. Non-string / missing / malformed valid_through -> None.

    R174 (2026-11-02): a channel can carry `valid_through: "YYYY-MM-DD"` to self-expire
    on that date - the enforcement here (and in initial_plan below) flips `enabled` to
    False once today > that date, so a temporary A/B test channel in the overlay drops
    out on its own without the operator having to remember a calendar date. The plan
    prints it (loud, with the date named) so expiry is visible, not silent.

    Comparing ISO dates as strings is correct: "2026-11-09" < "2026-11-10" lexically
    equals the chronological order for the YYYY-MM-DD form. The today argument is for
    the selftest; production callers leave it None and get the system date.
    """
    vt = ch.get("valid_through")
    if not isinstance(vt, str) or not vt:
        return None
    # Shape check without a parse: "YYYY-MM-DD" is 10 chars, two "-" at positions 4 and 7, digits elsewhere.
    if len(vt) != 10 or vt[4] != "-" or vt[7] != "-":
        return None
    if not (vt[:4].isdigit() and vt[5:7].isdigit() and vt[8:10].isdigit()):
        return None
    try:
        import datetime as _dt
        _today = today or _dt.date.today().isoformat()
    except Exception:
        return None
    return vt if _today > vt else None


def initial_plan(reg):
    # `default_enabled` is carried BESIDE `enabled`, never derived from it later, because the two
    # answer different questions and the answer to the first is destroyed by the time anyone needs
    # it: `enabled` is what will run after every flag and route word has been applied, while
    # `default_enabled` is what the registry shipped. The spend gate needs the difference - "this
    # channel is off unless someone asks" is only distinguishable from "this channel is on" once
    # both values exist. Deriving it downstream would mean re-reading the registry in a second
    # place, which is how the plan and the dispatcher came to disagree in round 23.
    out = {}
    for c, ch in reg["channels"].items():
        exp = _valid_through_expired(ch)
        out[c] = {"enabled": ch.get("enabled", True) and not exp,
                  "model": ch.get("model"),
                  "default_enabled": ch.get("enabled", True),
                  "spend_guard": ch.get("spend_guard") or None,
                  "panel": ch.get("panel"), "vendor": ch.get("vendor") or c,
                  "explicit_only": bool(ch.get("explicit_only")),
                  "kind": ch["kind"], "label": ch.get("label", c),
                  "effort": ch.get("effort"), "agent": ch.get("agent"),
                  "timeout": ch.get("timeout"),
                  "driver": ch.get("driver"),
                  "bypass_permissions": ch.get("bypass_permissions"),
                  "valid_through": ch.get("valid_through"),
                  "expired_on": exp,
                  "why": []}
        if exp:
            out[c]["why"].append("valid_through: expired on %s - this channel self-expired "
                                 "and is OFF until you remove or renew valid_through "
                                 "(R174, overlay time-bomb for test channels)" % exp)
    return out


# Panel words a human can type into a free-text route, resolved from the registry so the flag
# and the prose cannot drift apart. Longest first, for the same reason alias_index sorts that
# way: "дешевая панель" must win over "дешевая" or the leftover word confuses the entity scan.
def _panel_alias_index(reg):
    out = []
    for pname, p in (reg.get("panels") or {}).items():
        for al in [pname] + list(p.get("aliases") or []):
            out.append((al.lower(), pname))
    out.sort(key=lambda kv: -len(kv[0]))
    return out


def extract_panel(reg, text):
    """
    Pull a panel word out of free text and hand back (panel, the rest of the text).

    🔴 THIS IS NOT PART OF THE ENTITY SCAN, AND IT MUST NOT BE. A group word expands into
    channel tokens that `--only` then resurrects from `enabled: false` - that is the documented
    opt-in path. A panel does the opposite: it filters DOWN and never turns a channel on. Two
    opposite semantics cannot share the alias namespace without one of them silently becoming
    the other, so panel words are consumed HERE, before `_scan` ever sees the string, and the
    remaining text is what gets parsed for channels. The alternative - registering `cheap` as a
    group - would have been one line and would have resurrected every kit-only twin.
    """
    if not text:
        return None, text
    t = " " + text.lower().replace("ё", "е") + " "
    found = []
    spans = []
    for al, pname in _panel_alias_index(reg):
        for m in re.finditer(r"(?<![\w\-])" + re.escape(al) + r"(?![\w\-])", t):
            if any(m.start() < e and m.end() > s for s, e in spans):
                continue                       # already consumed by a longer panel alias
            spans.append((m.start(), m.end()))
            found.append((m.start(), pname, al))
    if not found:
        # 🔴🔴 A PANEL WORD THAT ALMOST MATCHED IS THE EXPENSIVE FAILURE, AND IT WAS SILENT.
        # «дешовая панель без grok» - one transposed letter - found no alias, so the panel word
        # vanished, `apply_route` happily handled `grok`, and the round ran the DEFAULT panel:
        # a typo that costs money and prints nothing. Two reviewers found it on 2026-08-15 and
        # both ranked it BLOCKER, correctly: this project's rule is «keep failures LOUD, keep
        # spending silent-proof», and this was the inverse. The evidence that a panel was MEANT
        # is either the head noun («панель» / «panel») or a token that starts like one of the
        # aliases; the stems are derived from the alias table so they cannot drift away from it.
        heads = ("панель", "панели", "панелью", "панелях", "panel", "panels")
        stems = {a[:5] for a, _ in _panel_alias_index(reg) if " " not in a and len(a) >= 6}
        words = re.findall(r"[\w\-]+", t)
        near = [w for w in words
                if w in heads or (len(w) >= 5 and any(w.startswith(s) for s in stems))]
        if near:
            raise RouteError(
                "this route looks like it names a panel (%s) but nothing there matches one. A "
                "near miss is the expensive failure: the word would be ignored and the round "
                "would run the DEFAULT panel (%r) without saying so. The words that work: %s."
                % (", ".join("%r" % w for w in sorted(set(near))), reg.get("default_panel"),
                   ", ".join(sorted(a for a, _ in _panel_alias_index(reg)))))
        return None, text
    # 🔴 A NEGATED PANEL IS A SILENT INVERSION, AND THIS WAS A DEFECT WRITTEN IN THIS ROUND.
    # The first version of this function matched the alias wherever it appeared, so «не
    # используй дешевую панель» SELECTED the cheap panel - the exact opposite of the sentence -
    # and then produced a confusing "no channel matched" error from the leftover words, which
    # is the worst possible pairing: the wrong thing happens and the message is about something
    # else. The entity scanner handles negation because markers and entities travel in one
    # ordered stream; panel words are consumed before that stream exists, so negation has to be
    # checked here or not at all. Refusing rather than complementing is deliberate: with exactly
    # two panels "not cheap" has an obvious answer, and the code must not encode "exactly two".
    # 🔴 SUBSTITUTION IS NOT NEGATION, AND TREATING IT AS ONE REFUSED A SENTENCE THAT MEANS
    # EXACTLY ONE THING. «стандартная панель вместо дешевой» has a marker before the SECOND
    # panel word, so the first draft's single NEG+SUBST prefix test fired and answered «a panel
    # cannot be negated» - about the word the human was discarding. Three reviewers hit it
    # independently. The rule that resolves it is the one `apply_route` already uses for models:
    # after «вместо», the LATER name wins. So SUBST selects, NEG refuses, and the difference is
    # that «вместо X» tells you what to drop AND what is left, while «не X» tells you only the
    # first half - which with three panels would be a guess.
    subst_at = [m.start() for w in SUBST for m in re.finditer(re.escape(w), t)]
    for s, pname, word in found:
        prefix = t[max(0, s - 40):s].rstrip(" ,.:;-—")
        if next((w for w in SUBST if prefix.endswith(w.rstrip())), None):
            continue                           # «вместо <panel>» - handled below, not an error
        hit = next((w for w in NEG if prefix.endswith(w.rstrip())), None)
        if hit:
            raise RouteError(
                "%r negates the panel word %r, and a panel cannot be negated - it names which "
                "room the review happens in, so there is always exactly one. Say which panel "
                "you DO want: %s, or use the substitution form («%s вместо ...»), which says "
                "both halves. (Channels CAN be negated: «%s панель, без grok» works.)"
                % (hit.strip(), word, ", ".join(sorted(reg.get("panels") or {})), pname, pname))
    names = {p for _, p, _ in found}
    chosen = found[0][1]
    if len(names) > 1:
        # «A вместо B» = A wins, and A is the one that has a substitution marker AFTER it.
        # (Getting this backwards is easy and silent: the first draft kept B.) Without such a
        # marker, two panels named in one breath is a real ambiguity and stops the run.
        keeps = {p for s, p, _ in found if any(s2 > s for s2 in subst_at)}
        if len(keeps) == 1:
            chosen = keeps.pop()
        else:
            raise RouteError(
                "this route names more than one panel (%s). A panel is which reviewers are in "
                "the room and there can only be one room - say which: %s. If you meant one "
                "INSTEAD OF the other, write it that way: «<panel> вместо <panel>»."
                % (", ".join("%r" % w for _, _, w in sorted(found)),
                   " or ".join(sorted(names))))
        # 🔴 The substitution marker has to be cut out WITH the panel words it joined, or the
        # leftover is a bare «вместо» with nothing behind it - and resolve() refuses exactly
        # that shape, on purpose, because it usually means a misspelt channel name. Fixing the
        # selection without fixing the leftover would have turned a wrong answer into a
        # confident refusal, which is not obviously better.
        lo, hi = min(s for s, _, _ in found), max(s for s, _, _ in found)
        for w in SUBST:
            for m in re.finditer(re.escape(w), t):
                if lo < m.start() < hi:
                    spans.append((m.start(), m.end()))
    # Cut the matched words out so the entity scanner never sees them. `_scan` pads with spaces
    # too, so the offsets line up after dropping the leading pad.
    keep, prev = [], 0
    for s, e in sorted(spans):
        keep.append(t[prev:s])
        prev = e
    keep.append(t[prev:])
    return chosen, "".join(keep).strip()


def _scan(text, idx):
    """Produce an ordered stream of ('neg'|'subst'|'only'|entity) tokens with their positions."""
    # R153 И-11: «don’t use codex» (U+2019, what phones and word processors type) ADDED codex. One char for one char,
    # so a position here is still the position in the text.
    t = " " + text.lower().replace("ё", "е").translate(_APOSTROPHES) + " "
    marks = []
    for kind, words in (("noise", _NOISE), ("neg", NEG), ("subst", SUBST), ("subst", SUBST_ANAPHOR), ("only", ONLY),
                        ("add", ADD)):
        for w in words:
            for m in re.finditer(re.escape(w), t):
                if w[0].isalnum() and (t[m.start() - 1].isalnum() or t[m.start() - 1] in "_-"):
                    # R153 И-8: a marker starts a word - «refuse codex» held «use » and ADDED codex. R153 И-11: a hyphen
                    # too - «не-используй codex» and «non-use codex» ADDED codex (r153i9 Grok G5).
                    continue
                if kind == "noise" and not re.match(r"\s*(?:[,:;\u2013\u2014-]|$)", t[m.end():]):
                    continue
                # 🔴🔴 A NEGATED ADD IS A NEGATION, AND GETTING THIS WRONG PUT THE $12 CHANNEL IN
                # A ROUND THAT SAID «NOT». Found by a reviewer, by execution, in the round that
                # created it: «Запусти все, НЕ включая Terra pro» matched the ADD word «включая»
                # inside «не включая», the ADD branch enabled the channel, and the user's «не»
                # became decoration. The inverse of the very bug this ADD word was added to fix,
                # one sentence away from the phrasing that authorises the channel - so the two
                # sentences a human would actually write meant the SAME thing and one of them
                # was a lie. Checked here rather than in apply_route because a marker's polarity
                # is a property of the token, not of the branch that later consumes it.
                before = t[max(0, m.start() - 14):m.start()]
                if kind in ("add", "only", "subst"):
                    if kind == "only" and re.search(r"(?:^|\s)%s\s*$" % _NEGATOR, before):
                        # R153 И-8: «запусти не только codex, но и grokbuild» / «not only codex» ADDS - the negated
                        # «только» was an exclusion, and the sentence dropped both names. R153 И-11: «don't only use
                        # codex» / «don't just use codex» too (they ran codex alone).
                        marks.append((m.start(), "add", w))
                        continue
                    if re.search(r"(?:^|\s)(?:without|кроме|без|%s)\s*$" % _NEGATOR, before) \
                            and not _WHY_NOT.search(before):
                        marks.append((m.start(), "neg", w))
                        continue
                    if kind == "only" and re.match(r"[\s,;:\u2013\u2014(\[«\"'-]+(?:не|нe|not)"
                                                   r"(?=[\s,;:\u2013\u2014.!?)\]»\"'-])", t[m.end():]):
                        # 🔴 R153 И-11: «только не codex» and «всё что угодно, только не codex» - the commonest Russian
                        # «anything but codex» - ran codex ALONE through every release: a bare «не» is no marker, so
                        # «только» kept its meaning (r153i9 MiMo Flash F1). «только не используй codex» reads the same.
                        marks.append((m.start(), "neg", w))
                        continue
                elif kind == "neg":
                    # «without excluding X» keeps X (Grok G4: it dropped the free ocspark13free for spark13cont)
                    if re.search(r"(?:^|\s)(?:without|%s)\s*$" % _NEGATOR, before) and not _WHY_NOT.search(before):
                        # R153 И-11: a negated exclusion includes - «не без ocspark13free» / «don't exclude
                        # ocspark13free» turned the free Spark OFF and the paid spark13cont ON (r153i9 Grok G7, G11).
                        marks.append((m.start(), "add", w))
                        continue
                    if w in ("кроме ", "except", "за исключением", "исключая", "excluding") and re.search(
                            r"(?:^|\s)(?:ничего|никого|никто|ничто|nothing|nobody)(?:\s+\w+)?[\s,\u2013\u2014-]*$",
                            t[max(0, m.start() - 30):m.start()]):
                        marks.append((m.start(), "only", w))       # R153 И-11: «ничего кроме X» = только X
                        continue
                marks.append((m.start(), kind, w))
    # 🔴 R153 И-8: THE LONGEST MARKER WINS. Every marker word was matched on its own, so «don't use codex» held the
    # NEG «don't use» AND the ADD «use » inside it; the collapse below kept the later one and the sentence ADDED the
    # EXPENSIVE codex (since R86, 2026-09-14, when «use » joined ADD; «dont use» the same; «just use codex» ran the
    # whole panel plus codex). A marker that starts inside a longer one is part of it - the ADD comment always
    # said «longest-first», and nothing did it.
    marks.sort(key=lambda mk: (mk[0], -len(mk[2])))
    kept, reach = [], -1
    for mk in marks:
        if mk[0] < reach:
            continue
        kept.append(mk)
        reach = max(reach, mk[0] + len(mk[2]))
    marks = [mk for mk in kept if mk[1] != "noise"]      # a connective has won its span and says nothing
    ents = []
    taken = []
    for al, ent in idx:                       # longest-first, so "5.6 sol" wins over "5.6"
        for m in re.finditer(r"(?<![\w\-])" + re.escape(al) + r"(?![\w\-])", t):
            if any(m.start() < e and m.end() > s for s, e in taken):
                continue                      # already consumed by a longer alias
            taken.append((m.start(), m.end()))
            ents.append((m.start(), "entity", ent))
    stream = sorted(marks + ents, key=lambda x: x[0])
    # A marker immediately followed by another marker ("не использовать ... а использовать
    # вместо") is one intent, not two; keep only the last marker before each entity run.
    cleaned = []
    for tok in stream:
        if cleaned and tok[1] != "entity" and cleaned[-1][1] != "entity":
            # 🔴 R153 И-8: «the last marker wins» dropped meaning across kinds. «codex не используй, а используй
            # grokbuild» lost its «не» and ran the EXPENSIVE codex; «только используй codex» and «только вместо X
            # возьми Y» lost the «только» and ran the whole panel (r153i7: Grok, Spark, MiMo Flash, agy). Same kind:
            # the last one, as before.
            first_kind, kind = cleaned[-1][1], tok[1]
            if first_kind == "neg" and kind != "neg":
                cleaned.append(tok)                   # both: the «не» binds the names before it (R86 hoist)
            elif first_kind == "only" and kind == "add":
                if tok[2] in _ADDITIVE:
                    cleaned[-1] = tok                 # R153 И-11: «только добавь codex» adds (Spark S3; 1.112.3 did)
                # else «только используй X» = only X
            elif first_kind == "only" and kind == "subst":
                cleaned.append(tok)                   # an «only» sentence whose names come after «вместо»
            elif first_kind == "subst" and kind == "add":
                cleaned[-1] = (cleaned[-1][0], "subst", _ADVERBIAL_SUBST)   # «вместо возьми Y»: instead (of that)
            else:
                cleaned[-1] = tok
            continue
        cleaned.append(tok)
    return cleaned


def _expand_groups(stream, reg):
    """
    Replace a group token with one token per member channel, in registry order, at the same
    position. Done here rather than inside apply_route so that every mode - neg, only, subst -
    keeps working unchanged: "не используй gemini" becomes two negations, "только agy" adds two
    names to the only-list. The alternative, teaching each branch about groups, is four places
    to forget one.
    """
    out = []
    for tok in stream:
        if tok[1] == "entity" and tok[2][0] == "group":
            pin = tok[2][2] if isinstance(tok[2][2], tuple) else None    # R190 И-9: (channel, model) of a voice word
            for c in group_members(reg, tok[2][1]) or []:
                out.append((tok[0], "entity", ("model", c, pin[1]) if pin and c == pin[0] else ("channel", c, None)))
        else:
            out.append(tok)
    return out


def _voice_group_of(reg, cname, mname):
    """R190 И-9: the group a model entry's `names_voice` names, when that group holds the channel; else None."""
    mv = (((reg.get("channels") or {}).get(cname) or {}).get("models") or {}).get(mname)
    g = mv.get("names_voice") if isinstance(mv, dict) else None
    return g if g and cname in (group_members(reg, g) or []) else None


def _voice_stream(text, stream, reg):
    """
    🔴 R190 И-9 (2026-11-28): A MODEL'S WORDS NAME ITS VOICE. Kit 1.125.0: «only qwen 3.8 max» started the PAID
    OpenRouter copy where the Qwen Code subscription CLI was ready, «only gpt 6.1 sol» started Codex on a machine
    without it while an asale / wokey copy could answer, «only grok 4.6» never reached the wokey copy: the words were
    MODEL aliases of one channel and the vendor words CHANNEL aliases of one channel
    (runs/r190-asale-wokey-models/i8/kit_plans_before.out). Two rewrites of the scanned stream, before groups expand:
    (a) a group word written right before (spaces / a hyphen between) a model alias of one of its members IS that model
        alias - «gpt 5.6 sol» is Codex at 5.6 Sol alone, «qwen 3.7 max» the OpenRouter copy at 3.7, «xai 4.6» Grok 4.6;
    (b) a model whose entry says `names_voice: <group>`, written without its channel's own name, becomes that group's
        token carrying the pin (channel, model): every transport of the voice, the cascade starts the first one ready
        here, the model stays pinned on its own channel, and the group is a family word - not a channel named by its
        own name (explicitly_named). «codex 6.1 sol» names the channel and stays Codex alone; `--set codex=6.1-sol`
        reads the same model alias as before (R141).
    """
    if not stream:
        return stream
    t = " " + text.lower().replace("ё", "е").translate(_APOSTROPHES) + " "
    groups = reg.get("groups") or {}
    out = []
    for i, tok in enumerate(stream):
        nxt = stream[i + 1] if i + 1 < len(stream) else None
        if (tok[1] == "entity" and tok[2][0] == "group" and nxt is not None and nxt[1] == "entity"
                and nxt[2][0] == "model" and nxt[2][1] in (group_members(reg, tok[2][1]) or [])):
            g = groups.get(tok[2][1]) or {}
            words = {str(a).lower().replace("ё", "е") for a in [tok[2][1]] + list(g.get("aliases") or [])}
            if any(t[tok[0]:tok[0] + len(w)] == w and re.fullmatch(r"[\s\-]*", t[tok[0] + len(w):nxt[0]])
                   for w in words):
                continue                                  # (a): the model alias after it carries the meaning
        out.append(tok)
    own = {tok[2][1] for tok in out if tok[1] == "entity" and tok[2][0] == "channel"}
    res = []
    for tok in out:
        if tok[1] == "entity" and tok[2][0] == "model" and tok[2][1] not in own:
            g = _voice_group_of(reg, tok[2][1], tok[2][2])
            if g:
                res.append((tok[0], "entity", ("group", g, (tok[2][1], tok[2][2]))))    # (b)
                continue
        res.append(tok)
    return res


_EFFORT_CANON = {"макс": "max", "максимум": "max"}


def _effort_words(text, stream, idx):
    """
    R190 И-9 (2026-11-28): the effort word written right after a channel's or a model's name - {position: (effort,
    [the channels at that position])}. Igor 2026-11-17: «GPT-6.1 Sol в codex так же добавь gpt 5.6 Sol Max и Xhigh для
    опции, и у меня и в kit, если пользователь захочет вручную изменить модель». R178 made the word legal there, and
    nothing read it: «codex 5.6 sol xhigh» ran Codex at its default effort. `stream` is the expanded stream.
    """
    t = " " + text.lower().replace("ё", "е").translate(_APOSTROPHES) + " "
    ent_pos = sorted({p for p, k, _ in stream if k == "entity"})
    out = {}
    for pos in ent_pos:
        vals = [v for p, k, v in stream if k == "entity" and p == pos]
        span = max([len(al) for al, ent in idx if ent in vals and t[pos:pos + len(al)] == al] or [0])
        if not span:
            continue
        nxt = next((p for p in ent_pos if p > pos), len(t))
        m = re.match(r"[\s,:\-]*([a-zа-я]+)(?![\w\-])", t[pos + span:nxt])
        if m and m.group(1) in _EFFORT_WORDS:
            out[pos] = (_EFFORT_CANON.get(m.group(1), m.group(1)), [v[1] for v in vals])
    return out


def _route_has_entity(reg, text):
    """True when the text names at least one channel, model or group the registry knows."""
    if not text:
        return False
    return any(t[1] == "entity" for t in _scan(text, alias_index(reg)))


def _detect_silent_drop(text, stream, alias_idx, reg):
    """
    Refuse routes where model-looking words after a known channel would be dropped silently
    because no alias matched them. #44 criterion 1, measured 2026-09-11: the route
    «только codex 5.9 Nova Ultra» ran gpt-5.5 with no line in the plan naming what happened
    to «5.9»/«Nova»/«Ultra». Silent substitution to a model the user did not spell is the exact
    failure mode this router exists to prevent - the router raises so the user can decide
    rather than guesses.

    [SUPERSEDED in part by R178, 2026-11-13: a Cyrillic word the registry spells models with («про», «флеш») is
    examined too, and so are the words after a MODEL alias - see the R178 block in the body.]
    Only Latin/digit runs are examined: Cyrillic prose («второе мнение», «остальные модели») is
    not a model-name candidate on purpose - the false positives would train people to disable
    the whole check. A run is "significant" if it either carries a digit AND a letter / . / -
    («5.9», «v2», «gpt-6») or is a pure-letter run of length >= 4 («Nova», «Ultra»); a lone
    short digit like «2» in «2 голоса» does NOT trigger.

    Only channels that have NO matched model entity in the same clause are protected. A route
    that DID pin a model («5.6 Sol Max») is left alone: the trailing decorator is legal so long
    as the router's model choice was actually spelled out.

    Escape hatches once criteria 2/3 land: `--set <chan>=<slug>` accepted for http/openrouter/
    oai/codex/claudecli/grokcli, and `--new-channel <kind>:<vendor>/<model>` writing into the
    user's overlay. Until then, `--set` refuses unlisted slugs with a message that names them,
    which is still louder than the router picking a default.
    """
    if not text:
        return
    t = " " + text.lower().replace("ё", "е") + " "
    covered = [False] * len(t)
    for al, _ in alias_idx:
        for m in re.finditer(r"(?<![\w\-])" + re.escape(al) + r"(?![\w\-])", t):
            for j in range(m.start(), m.end()):
                covered[j] = True
    for words in (NEG, SUBST, ONLY, ADD):
        for w in words:
            for m in re.finditer(r"(?<![\w\-])" + re.escape(w) + r"(?![\w\-])", t):
                for j in range(m.start(), m.end()):
                    covered[j] = True

    # 🔴 R178 (2026-11-13): A WORD AFTER A MODEL ALIAS WAS NEVER READ. «только глм 5.3 флеш» and "only glm 5.3 flash" ran
    # orglm53's PAID GLM 5.3: «глм 5.3» is that channel's model alias, «флеш» fell through, and GLM 5.3 Flash - the model
    # the human named - did not run (runs/r178-route-residuals/probe_before_off.out). A word right after a model alias
    # that the registry spells OTHER models with stops the route now; this model's own words and the effort words stay
    # legal («codex 5.6 sol max», R90).
    vocab = _model_words(reg)
    ent_pos = sorted(p for p, k, _ in stream if k == "entity")
    for mpos, k, v in stream:
        if k != "entity" or v[0] != "model":
            continue
        span = next((len(al) for al, ent in alias_idx if ent == v and t[mpos:mpos + len(al)] == al), 0)
        nxt = next((p for p in ent_pos if p > mpos), len(t))
        own = _own_words(reg, v[1])
        extra = [w for _, w in _uncovered_words(t, covered, mpos + span, nxt)
                 if w in vocab and w not in own and w not in _EFFORT_WORDS and w not in _FUNCTION_WORDS
                 and w not in _CONNECTOR_WORDS]
        if not extra:
            continue
        written = t[mpos:mpos + span].strip()
        head = written.split()[0] if written else ""
        cands = sorted({al for al, _ in alias_idx if all(w in al.split() for w in extra)})
        near = [al for al in cands if head and head in al.split()] or cands
        raise RouteError(
            "route names the model %r (%s) followed by %s - %s the registry spells other models with. Rather than "
            "run %s while more was written, the router stops (R178, 2026-11-13: «только глм 5.3 флеш» ran the paid "
            "GLM 5.3, not GLM 5.3 Flash). Name the model as the registry spells it%s."
            % (written, v[1], ", ".join("%r" % w for w in extra), "a word" if len(extra) == 1 else "words",
               v[2] or v[1], (" - for example: " + ", ".join(near[:12])) if near else ""))

    channels_in_stream = [(pos, val) for pos, kind, val in stream
                          if kind == "entity" and val[0] == "channel"]
    if not channels_in_stream:
        return

    # 🔴 R177 (2026-11-08): THE WORDS AFTER A GROUP WORD WERE NEVER READ. _expand_groups puts every member of a group
    # at the group word's position, and this walk measured each member's span by a CHANNEL alias of that member, which
    # is not what is written there: `chan_len` fell back to the member's id («ormimo26flash», 13 characters) and the
    # interval began past the words that followed. «mimo 2.6 pro» therefore added the mimo group, whose default-off
    # MiMo Pro channels a group may not start, so of its members only the free MiMo Flash would have run (dry run,
    # runs/r177-route-mimo-pro/probe_dry_base.out) - silently, while the human had named another model. One written
    # word is one unit now: the members at one position are walked together, the span is the alias written there, and
    # a model alias of ANY member pins the model (has_model) or makes a word model-looking (alias_words).
    units = []
    for pos, val in channels_in_stream:
        if units and units[-1][0] == pos:
            units[-1][1].append(val[1])
        else:
            units.append((pos, [val[1]]))
    groups = reg.get("groups") or {}
    for i, (cpos, names) in enumerate(units):
        end_pos = units[i + 1][0] if i + 1 < len(units) else len(t)
        # R190 И-9: a voice word puts its model token and its other transports at ONE position - the model is named.
        has_model = any(k == "entity" and v[0] == "model" and ((cpos < pos < end_pos and v[1] in names) or pos == cpos)
                        for pos, k, v in stream)
        if has_model:
            continue
        chan_len, gword = 0, None
        for al, ent in alias_idx:                     # longest first, as _scan matched it
            if t[cpos:cpos + len(al)] != al:
                continue
            if ent[0] == "channel" and ent[1] in names:
                chan_len = len(al)
                break
            if ent[0] == "group" and set(names) <= set((groups.get(ent[1]) or {}).get("channels") or []):
                chan_len, gword = len(al), ent[1]
                break
        chan_end = cpos + chan_len
        # Walk the interval and collect runs of [A-Za-z0-9.-] that no alias or marker covers.
        interval = t[chan_end:end_pos]
        runs = []
        cur = []
        cur_start = None
        for j, c in enumerate(interval):
            pos = chan_end + j
            if covered[pos] or not re.match(r"[A-Za-z0-9.\-а-я]", c):
                if cur:
                    runs.append((cur_start, "".join(cur)))
                    cur, cur_start = [], None
                continue
            if not cur:
                cur_start = pos
            cur.append(c)
        if cur:
            runs.append((cur_start, "".join(cur)))
        significant = []
        # R141: a word that is PART of one of this channel's own model aliases is model-looking by
        # construction, whatever its length. «только codex sol» (three Sol models listed) and
        # «только codex 7 sol» ran the default gpt-5.5 in silence: «sol» is three letters, «7» one.
        # R177: after a group word, the model aliases of EVERY member («gemini 4 pro»: «pro» is a word of «3.1 pro»);
        # a function word («or», «and») is never model-looking - the alias words of a big group hold «or».
        # R197 И-2: a group may name a channel only the operator's settings define (opus47voice -> wkopus47); in the kit
        # that member is absent, and it has no aliases to add here.
        alias_words = {w for cname in names if cname in reg["channels"]
                       for mv in (reg["channels"][cname].get("models") or {}).values()
                       for a in (mv or {}).get("aliases") or [] for w in str(a).lower().split()}
        for pos, w in runs:
            w = w.strip(".-")
            if not w or w in _FUNCTION_WORDS:
                continue
            if w in _EFFORT_WORDS and any((reg["channels"].get(c) or {}).get("kind") == "codex" for c in names):
                continue                    # R190 И-9: «codex xhigh» - the effort word is read (_effort_words)
            if re.search(r"[а-я]", w):
                # R178: a Cyrillic word is model-looking only when the registry spells models with it («про», «флеш»);
                # Cyrillic prose («остальные», «второе мнение») never is. «только мимо про» ran the free MiMo Flash.
                if (w in alias_words or w in vocab) and w not in _EFFORT_WORDS and w not in _CONNECTOR_WORDS:
                    significant.append((pos, w))
                continue
            has_digit = bool(re.search(r"[0-9]", w))
            has_letter = bool(re.search(r"[A-Za-z]", w))
            if w in alias_words:
                significant.append((pos, w))
            elif has_digit and (has_letter or "." in w or "-" in w) and len(w) >= 2:
                significant.append((pos, w))
            elif has_letter and not has_digit and len(w) >= 4:
                significant.append((pos, w))
        if not significant:
            continue
        # Extract original casing from `text` (positions in t are +1 because of the leading space).
        shown = []
        for pos, w in significant:
            src = text[pos - 1:pos - 1 + len(w)]
            shown.append(src if src else w)
        if len(names) > 1:
            known = sorted({str(a) for cname in names for mv in (reg["channels"][cname].get("models") or {}).values()
                            for a in (mv or {}).get("aliases") or []})
            raise RouteError(
                "route names the group %r (%s) followed by word(s) not in the registry: %s. A group word pins no "
                "model: the members that are on by default would run and the model these words name would not "
                "(R177, 2026-11-08: «mimo 2.6 pro» added the mimo group, of which only the free MiMo Flash would "
                "have run). Name the model or the channel as the registry spells it - this group's members answer "
                "to: %s." % (gword or names[0], ", ".join(names), ", ".join("%r" % w for w in shown),
                             ", ".join(known[:30]) + (" ..." if len(known) > 30 else "")))
        cname = names[0]
        default = reg["channels"][cname].get("model")
        known = list((reg["channels"][cname].get("models") or {}).keys())
        raise RouteError(
            "route names channel %r followed by word(s) not in the registry: %s. Rather than "
            "silently run this channel's DEFAULT model (%s), the router refuses so you can "
            "decide - a silent substitution to a model the user did not ask for is the failure "
            "mode this router exists to prevent (measured 2026-09-11 on «только codex 5.9 Nova "
            "Ultra»). Two ways forward:\n"
            "  * pin the intended slug explicitly - `--set %s=<slug>` - and check the plan;\n"
            "  * add it to your overlay settings with `--new-channel <kind>:<vendor>/<model>`\n"
            "    (both will be accepted for http/openrouter/oai/codex/claudecli/grokcli in a\n"
            "    later release; agy/opencode/hermes fix their model at the CLI itself, so an\n"
            "    unlisted slug there is still refused).\n"
            "Known model aliases for %s: %s."
            % (cname, ", ".join("%r" % w for w in shown), default,
               cname, cname, ", ".join(known) or "(none)"))


_ROUTE_MARKERS = ("neg", "subst", "only", "add")


def _swap_reversed(stream, text, strict):
    """
    🔴 R153 И-11: «A -> B», «A, замени на B», «A replace with B» = «B вместо A» - the REPLACED channel comes first. The
    И-7 order rule («the word before вместо is the replacement») read them backwards: «kimik3 -> kimik3free» ran the
    PAID kimik3 and dropped the free one from 1.112.3 on. With one written word on each side (a model of the same
    channel beside it does not count: «codex 5.5 -> 6.1 sol») the two words trade places, positions kept, and the
    marker becomes «вместо»; any other shape is refused (strict) or left as it is (lenient).
    """
    out = list(stream)
    for k, tok in enumerate(stream):
        if tok[1] != "subst" or tok[2] not in _REVERSED_SUBST:
            continue
        lo, hi = k, k + 1
        while lo > 0 and out[lo - 1][1] == "entity":
            lo -= 1
        while hi < len(out) and out[hi][1] == "entity":
            hi += 1
        left, right = out[lo:k], out[k + 1:hi]
        one = all(len({t[0] for t in side}) == 1 or len({t[2][1] for t in side}) == 1 for side in (left, right))
        if left and right and one:
            a, b = k, k + 1
            while a > lo and out[a - 1][0] == out[k - 1][0]:
                a -= 1
            while b < hi and out[b][0] == out[k + 1][0]:
                b += 1
            pl, pr = out[k - 1][0], out[k + 1][0]
            out[a:b] = ([(pl, "entity", t[2]) for t in out[k + 1:b]] + [(tok[0], "subst", "вместо")]
                        + [(pr, "entity", t[2]) for t in out[a:k]])
            continue
        if strict:
            raise RouteError(
                "%r uses «%s», which names the channel to REPLACE first («A %s B» = run B instead of A), but it does "
                "not stand between exactly one name on each side, so the router cannot tell what replaces what. Say "
                "«B вместо A», one swap at a time («kimik3free вместо kimik3, grokbuild вместо codex»)."
                % (text, tok[2].strip(), tok[2].strip()))
    return out


def _join_subst_targets(stream, text=None):
    """R153 И-11: «вместо kimik3 и codex возьми grokbuild» replaced kimik3 only and STARTED codex (r153i9 Grok G3; old):
    the names between a «вместо» and the add word that introduces the replacement are ONE target (one position)."""
    out = list(stream)
    t = None if text is None else " " + text.lower().replace("ё", "е").translate(_APOSTROPHES) + " "
    for k, tok in enumerate(out):
        if tok[1] != "subst" or tok[2] in _SUBST_ANAPHOR_SET:
            continue
        j = k + 1
        while j < len(out) and out[j][1] == "entity":
            j += 1
        if j < len(out) and out[j][1] == "add" and len({t[0] for t in out[k + 1:j]}) >= 2:
            p0 = out[k + 1][0]
            out[k + 1:j] = [(p0, "entity", t[2]) for t in out[k + 1:j]]
            continue
        # R153 И-12 (r153i11 agy A1): an INFIX «вместо» (a name right before it, no comma between) takes the names after
        # it that are JOINED to the first by «и» / «,» / "and" - «grokbuild вместо kimik3 и codex» replaced kimik3 and
        # STARTED codex (old too). «только grokbuild, вместо codex agy38flash» stays a prefix (И-11 controls).
        if t is None or k == 0 or out[k - 1][1] != "entity" or j - k < 3:
            continue
        if re.search(r"[,;!?\u2013\u2014]", t[out[k - 1][0]:out[k][0]]):
            continue
        e = k + 2
        while e < j and (out[e][0] == out[e - 1][0]
                         or re.search(r"(?:,|(?<!\w)(?:и|and)(?!\w))", t[out[e - 1][0]:out[e][0]])):
            e += 1
        if len({tk[0] for tk in out[k + 1:e]}) >= 2:
            p0 = out[k + 1][0]
            out[k + 1:e] = [(p0, "entity", tk[2]) for tk in out[k + 1:e]]
    return out


def _route_stream(stream, text=None, strict=False):
    """
    R153 И-7: put a route's tokens in the order BOTH readers walk them - apply_route (strict) and _selection_tokens
    (lenient, never raises). One copy, because two copies of this grammar drifted (r153i6: 5 of 5 reviewers).

    Entities before the first marker: «в codex используй 5.6 sol» / «grokbuild не используй» -> the marker moves to
    the front (R86). «kimik3free вместо kimik3» -> an implicit «add» goes in front instead: the entity before
    «вместо» is the replacement, the one after it the target (the hoist read it backwards). «codex, не используй
    grokbuild» -> names on BOTH sides of a «не»: strict refuses (is codex kept or dropped?), lenient hoists.
    R153 И-11: first the reversed markers turn round («A -> B» = «B вместо A», _swap_reversed) and «вместо A и B
    возьми C» gets one target (_join_subst_targets).
    """
    stream = _join_subst_targets(_swap_reversed(list(stream), text, strict), text)
    first = next((i for i, t in enumerate(stream) if t[1] in _ROUTE_MARKERS), None)
    if not first:
        return stream
    lead, marker, rest = stream[:first], stream[first], stream[first + 1:]
    if marker[1] == "subst":
        return [(lead[0][0], "add", "")] + stream
    if marker[1] == "neg" and rest and rest[0][1] == "entity" and strict:
        names = ", ".join(dict.fromkeys(t[2][1] for t in lead if t[1] == "entity"))
        raise RouteError(
            "%r names %s BEFORE its exclusion («не ...») and more channels after it, so it cannot say whether %s "
            "is kept or dropped (until 1.112.3 it was dropped with the rest). Say «только %s, не используй ...» "
            "(that and nothing else), «включая %s, не используй ...» (the usual set and that), or put every name "
            "you exclude after the «не»." % (text, names, names, names, names))
    return [marker] + lead + rest


def _logical_tokens(stream):
    """R153 И-7: (kind, value) for a marker, ("entity", [vals]) for one written word - a group's members together."""
    out = []
    for tok in stream:
        if tok[1] != "entity":
            out.append([tok[1], tok[2], None])
        elif out and out[-1][0] == "entity" and out[-1][2] == tok[0]:
            out[-1][1].append(tok[2])
        else:
            out.append(["entity", [tok[2]], tok[0]])
    return [(k, v) for k, v, _pos in out]


def _names(vals):
    return ", ".join(dict.fromkeys(v[1] for v in vals or []))


def _subst_kind(lt, i, pending_neg, prev_sel, neg_run):
    """
    R153 И-8: what the «вместо» at lt[i] means - ONE decision, asked by apply_route and _selection_tokens alike
    (lt = _logical_tokens of the ordered stream; pending_neg / prev_sel / neg_run = the walker's state there).
      «не используй X, вместо него Y», «kimik3, вместо него kimik3free», «..., вместо возьми Y»: 'anaphora' - the
          target is what the sentence just named (the «не» run, or the chosen word);
      «не используй X вместо Y» (one name each side): 'anaphora' - X is dropped and Y runs;
      «не используй X, вместо A возьми B» / «..., вместо A B»: 'prefix' - A is the target (r153i7 MiMo Flash: the
          anaphora read A as a replacement and ran it);
      «Y вместо X»: 'infix'; «Y, вместо A возьми B»: 'prefix', Y stays chosen (agy: «только codex, вместо codex
          возьми grokbuild» kept the EXPENSIVE codex as an infix source);
      'refuse:neg-list' - «не используй A, B вместо C» reads two ways with opposite money; 'refuse:anaphor' - a
          pronoun with nothing before it; 'refuse:dangling' - no name after «вместо».
    """
    word = lt[i][1]
    n1 = lt[i + 1][0] if i + 1 < len(lt) else None
    n2 = lt[i + 2][0] if i + 2 < len(lt) else None
    if word in _SUBST_ANAPHOR_SET:
        return "anaphora" if (pending_neg is not None or prev_sel is not None) else "refuse:anaphor"
    if n1 != "entity":
        return "refuse:dangling"
    if pending_neg is not None:
        if n2 == "add":
            return "prefix"
        if neg_run >= 2:
            # R153 И-11: «не используй grokbuild, kimik3free вместо kimik3 codex» ran codex and dropped the free
            # kimik3free; the other reading keeps kimik3free and drops codex (r153i9 Grok G11c/G13) - two readings.
            return "refuse:neg-list"
        return "prefix" if n2 == "entity" else "anaphora"
    if prev_sel is not None:
        return "prefix" if n2 == "add" else "infix"
    return "prefix"


def _dangling_subst_msg(text, vals):
    return ("%r says «вместо»%s but names nothing to run in its place, so the run would keep what it was told to "
            "replace. Say «вместо X возьми Y» or «Y вместо X»."
            % (text, (" about " + _names(vals)) if vals else " with no name after it"))


def _trailing_neg_msg(text, lt, i):
    j = max((k for k in range(i) if lt[k][0] in _ROUTE_MARKERS), default=-1)
    before = [v for k in range(j + 1, i) if lt[k][0] == "entity" for v in lt[k][1]]
    if not before:
        # R153 И-11: «не используй ничего, только codex» was told «after names ... (none)» (r153i9 MiMo Flash F-Q3a).
        return ("%r has a «не ...» with no channel name after it, so it is not clear what it drops. Put the names you "
                "exclude right after it: «не используй X»; for «nothing but X» say «только X»." % text)
    return ("%r ends a «не ...» with no name after it, after names the sentence already gave another instruction "
            "(%s): it cannot say which of them the «не» drops (r153i7: «kimik3 вместо kimik3free не используй» ran the "
            "PAID kimik3). Put the names you exclude right after it: «не используй X»."
            % (text, _names(before) or "none"))


def _subst_refusal(text, role, lt, i, pending_neg, prev_sel):
    after = _names(lt[i + 1][1]) if i + 1 < len(lt) and lt[i + 1][0] == "entity" else ""
    if role == "refuse:neg-list":
        j = max((k for k in range(i) if lt[k][0] == "neg"), default=-1)
        dropped = [v for k in range(j + 1, i) if lt[k][0] == "entity" for v in lt[k][1]]
        last = _names(pending_neg)
        rest = _names([v for v in dropped if v[1] not in {p[1] for p in pending_neg or []}])
        return ("%r reads two ways: drop %s and keep %s («не используй ... вместо %s»), or drop %s and run %s instead "
                "of %s. Say «не используй %s, используй %s вместо %s», or put the swap first: «%s вместо %s, не "
                "используй %s»." % (text, _names(dropped), after, after, rest, last, after, rest, last, after,
                                     last, after, rest))
    if role == "refuse:anaphor":
        earlier = [v for k in range(i) if lt[k][0] == "entity" for v in lt[k][1]]
        if earlier:
            # R153 И-11: «вместо codex возьми grokbuild, вместо него agy38flash» was told «names nothing before it»
            # with two names before it (r153i9 MiMo Flash F-Q3b).
            return ("%r says «%s», and it cannot tell which earlier name that points back at (%s). Name it: «вместо X "
                    "возьми Y»." % (text, lt[i][1], _names(earlier)))
        return ("%r says «%s» but names nothing before it to replace. Say «вместо X возьми Y»."
                % (text, lt[i][1]))
    return _dangling_subst_msg(text, prev_sel or pending_neg)


# R153 И-11: the second reader's own word lists - deliberately NOT _scan's markers (see _negation_guard).
# 🔴 R153 И-12 (2026-10-17, panel r153i11): THE SECOND READER LOOKED AT TWO WORDS BEFORE A NAME, FROM ONE LIST.
# Spark, agy and the И-12 extensions found 30+ sentences that ran codex while saying not to: a negation 3+ words out
# («добавь grokbuild, не запускай сегодня codex»), AFTER the name («codex не нужен, возьми grokbuild», «а codex
# пропусти», «codex в сторону»), or a word no list had («запрети», «никакого», «за исключением», "ban", "shan't"); and
# it stopped «не исключительно codex, но и grokbuild» and «добавь grokbuild и не забудь codex», which 1.112.4 ran.
_GUARD_NE = frozenset(("не", "нe", "нет", "нельзя", "not", "no", "never", "cannot", "dont", "doesnt", "didnt", "wont",
                       "cant", "isnt", "arent", "hasnt", "havent", "shouldnt"))
_GUARD_NE_RE = re.compile(r"(?:%s)n't$" % _NT_AUX)
_GUARD_NI = frozenset(("ни", "neither", "nor"))
_GUARD_OTHER = frozenset(("без", "кроме", "минус", "убери", "убрать", "уберите", "without", "except", "excluding",
                          "exclude", "skip", "ban", "avoid", "drop", "forbid", "omit", "minus"))
_GUARD_STEMS = ("исключ", "выключ", "отключ", "пропуст", "запрет", "запрещ", "отмен", "невозмож", "отстав", "exclud")
_GUARD_PAIRS = frozenset((("в", "сторону"), ("забудь", "про"), ("забудьте", "про"), ("забудь", "о"),
                          ("leave", "out"), ("leaving", "out"), ("other", "than"), ("apart", "from")))
_GUARD_FORWARD = frozenset(("без", "кроме", "минус", "without", "except", "excluding", "minus", "исключая",
                            "исключением", "other", "apart", "ни", "neither", "nor", "no"))   # determiners: the NEXT name
_GUARD_CANCEL = frozenset(("только", "лишь", "исключительно", "просто", "only", "just", "merely", "simply"))
_GUARD_POSITIVE = frozenset(("забудь", "забывай", "забудьте", "стесняйся", "стесняйтесь", "бойся", "бойтесь",
                             "сомневайся", "forget", "hesitate"))
_GUARD_NOTHING = frozenset(("ничего", "никого", "никто", "ничто", "nothing", "nobody", "none"))
_GUARD_BUT = frozenset(("кроме", "except", "but", "excluding", "исключая", "исключением"))
_GUARD_STOP = frozenset((",", ";", ".", "!", "?", "но", "а", "однако", "зато", "если", "когда", "пока", "but",
                         "however", "if", "when", "unless", "while", "because"))
_GUARD_AND = frozenset(("и", "and"))
_GUARD_GO = frozenset(("добавь", "добавить", "добавьте", "используй", "используйте", "использовать", "возьми",
                       "возьмите", "бери", "выбери", "поставь", "запусти", "запустите", "включи", "add", "use", "pick",
                       "choose", "run", "include", "take"))


def _guard_kind(w, nxt):
    """'ne' | 'ni' | 'other' | None: is one word a negation, for the second reader (its own lists, no markers)."""
    if w in _GUARD_CANCEL or w in _GUARD_NOTHING:
        return None
    if (w, nxt) in _GUARD_PAIRS:
        return "other"
    if w in _GUARD_NE or _GUARD_NE_RE.match(w):
        return "ne"
    if w in _GUARD_NI or w.startswith("никак"):
        return "ni"
    if w in _GUARD_OTHER or w.startswith(_GUARD_STEMS):
        return "other"
    return None


def _negation_guard(text, stream, plan, chosen, reg=None):
    """
    🔴 R153 И-11 (2026-10-17): A SECOND READER THAT IS NOT A MIRROR. Three rounds in a row (r153i6, r153i7, r153i9)
    found sentences that ran a channel the speaker had excluded, and each passed the suite's agreement check: apply_route
    and _selection_tokens share _scan and _route_stream, so a defect both readers share is invisible to a test that
    compares them («только не codex» ran codex ALONE through every release). This reader knows no markers and never
    changes a plan; it only refuses.

    R153 И-12: it reads the CLAUSE (up to , ; . ! ? and «но / а / если», "but / if") of every channel's LAST mention.
    A negation word goes to the NEXT name in its clause, or - when no name follows and it is not a preposition («без»,
    «кроме», "without") - to the name right before it («codex не нужен»). Cancels: «не только / лишь / исключительно /
    просто X», «не забудь / не стесняйся», «ничего / никто (другого) кроме X», «why not / почему бы не»; «и» + a
    positive verb closes a negation («не меняй панель и добавь codex»); «ни ... не» is one negation, any other pair a
    double negation (even). A channel the route would RUN with an odd count stops the run. `chosen` is kept for the
    callers; every mentioned channel that runs is read («используй всё, за исключением codex» ran it from the panel).
    """
    t = " " + text.lower().replace("ё", "е").translate(_APOSTROPHES) + " "
    toks = [(m.start(), m.group()) for m in re.finditer(r"[\w']+|[^\w\s']", t)]
    words = [w for _, w in toks]
    n = len(words)
    names, last = {}, {}
    for pos, kind, ent in stream:
        if kind != "entity":
            continue
        i = next((k for k, (st, w) in enumerate(toks) if st <= pos < st + len(w)), None)
        if i is None:
            continue
        chans = list(group_members(reg, ent[1]) or []) if ent[0] == "group" and reg else [ent[1]]
        names.setdefault(i, []).extend(chans)
        for c in chans:
            last[c] = max(i, last.get(c, -1))
    kinds = [None if k in names else _guard_kind(w, words[k + 1] if k + 1 < n else "") for k, w in enumerate(words)]
    stop = [w in _GUARD_STOP for w in words]
    for k in range(n):
        nxt = words[k + 1] if k + 1 < n else ""
        if kinds[k] == "ne" and (nxt in _GUARD_CANCEL or nxt in _GUARD_POSITIVE):
            kinds[k] = None                                      # «не только X», «не забудь X»
            if nxt in _GUARD_POSITIVE:
                kinds[k + 1] = None                              # «не забудь про X»
        if kinds[k] == "ne" and k and (words[k - 1] in ("why", "почему")
                                       or (words[k - 1] == "бы" and k > 1 and words[k - 2] == "почему")):
            kinds[k] = None                                      # «why not skip X» skips X
        if words[k] in _GUARD_NOTHING or (words[k] == "no" and nxt == "one"):
            if words[k] == "no":
                kinds[k] = None                                  # «no one but X» = only X
            for m in range(k + 1, min(n, k + 5)):
                if words[m] in _GUARD_BUT:
                    kinds[m], stop[m] = None, False              # «ничего (другого) кроме X» = только X
                    break
    count, said = {}, {}
    for k in range(n):
        if not kinds[k]:
            continue
        hi = next((m for m in range(k + 1, n) if stop[m]), n)
        lo = next((m for m in range(k - 1, -1, -1) if stop[m]), -1)
        target, closed, seen_and = None, False, False
        for j in range(k + 1, hi):
            if j in names:
                target = j
                break
            if words[j] in _GUARD_AND:
                seen_and = True
            elif seen_and and words[j] in _GUARD_GO:
                closed = True                                    # «не меняй панель и добавь codex»
                break
        if target is None and not closed and words[k] not in _GUARD_FORWARD and not words[k].startswith("никак"):
            for j in range(k - 1, lo, -1):
                if words[j] in _GUARD_AND:
                    break
                if j in names:
                    target = j                                   # «codex не нужен», «codex в сторону»
                    break
        if target is not None:
            count.setdefault(target, [0, 0, 0])[("ne", "ni", "other").index(kinds[k])] += 1
            said.setdefault(target, words[k])
    for chan, i in last.items():
        if chan not in plan or not plan[chan]["enabled"] or i not in count:
            continue
        ne, ni, other = count[i]
        if (ne + other if ne + other else ni) % 2:
            w = said[i]
            raise RouteError(
                "%r has «%s» on %s (in the same clause as its name), and this route would RUN %s: the router's grammar "
                "and a plain reading of the words disagree, and that gap is money. Say «не используй %s» to drop it, "
                "or name it without the «%s» («добавь %s», «только %s») to run it."
                % (text, w, chan, chan, chan, w, chan, chan))


def apply_route(plan, reg, text):
    """Interpret free text into plan mutations. Raises RouteError rather than guessing."""
    idx = alias_index(reg)
    stream = _expand_groups(_voice_stream(text, _scan(text, idx), reg), reg)     # R190 И-9: a model's words name its voice
    if not any(t[1] == "entity" for t in stream):
        raise RouteError("no channel or model in this route matched the registry: %r. "
                         "Known aliases: %s" % (text, ", ".join(sorted(a for a, _ in idx))))
    # 🔴 R90 2026-09-14: refuse to drop model-looking words after a known channel.
    # See _detect_silent_drop for the full rationale and #44 criterion 1 in BACKLOG.md.
    _detect_silent_drop(text, stream, idx, reg)
    scanned = stream                    # R153 И-11: the positions as written, for _negation_guard
    # R190 И-9: an effort word after Codex's name or one of its models sets this run's Codex effort (clamped to the
    # model's own ladder in the tier block); after another channel's name it changes nothing - and the plan says so.
    for _pos, (word, chans) in sorted(_effort_words(text, stream, idx).items()):
        for c in chans:
            if c not in plan:
                continue
            if (reg["channels"].get(c) or {}).get("kind") == "codex":
                plan[c]["_effort_asked"] = word
            else:
                plan[c]["why"].append("route: the effort word %r is read for Codex only (R190 И-9) - %s keeps its own "
                                      "effort" % (word, c))

    # 🔴 R86 2026-09-14 / R153 И-7 2026-10-16: ENTITIES BEFORE THE FIRST MARKER. Russian puts the object first
    # («в codex используй 5.6 sol»), so R86 hoisted that marker to the front - right for «используй» and for a
    # trailing «не используй», BACKWARDS for «вместо»: «kimik3free вместо kimik3» became «вместо kimik3free kimik3»,
    # and the router switched OFF the free channel the human asked for and ON the paid one it was told to replace
    # (`runs/r153-t107-kimi-mimo/i7/route_probe2_i7.py`, H2) - the very «X вместо Y» the refusal below recommends.
    # _route_stream is the ONE place that orders the tokens, for this loop and for _selection_tokens alike.
    stream = _route_stream(stream, text, strict=True)

    lt = _logical_tokens(stream)
    mode = None
    pending_neg = None      # the entities a following "вместо" replaces («не X, вместо него Y»)
    neg_run = 0             # R153 И-8: how many names the current «не» covers («не используй A, B вместо C»)
    subst_target = None     # the entities a leading «вместо» replaces («вместо X возьми Y»)
    repl_open = False       # after a completed «вместо X Y», further entities are further replacements
    infix_from = None       # «Y вместо X»: the entities Y, already selected, that replace X
    resume_mode = None      # ... and the mode the sentence returns to after X
    prev_sel = None         # what the previous word selected (only/add): the Y of «Y вместо X»
    only_seen = False       # R153 И-8: «только вместо X возьми Y» is an «only» sentence with no name after «только»
    last_targets = []
    only_list = []
    selected = []           # what «добавь»/«плюс» or a replacement switched on - part of an «only» sentence too

    def _replaced(chan, by):
        plan[chan]["enabled"] = False
        plan[chan]["_route_off"] = True
        plan[chan]["why"].append("route: replaced by %s" % (by or "what the route names instead"))
        only_list[:] = [c for c in only_list if c != chan]
        selected[:] = [c for c in selected if c != chan]

    # A group word expands into one token per member at ONE position; _logical_tokens hands the loop the members of
    # one written word together, so «вместо кими возьми X» replaces the whole family, not just its first member.
    for i, (kind, vals) in enumerate(lt):
        if kind in _ROUTE_MARKERS:
            nxt = lt[i + 1][0] if i + 1 < len(lt) else None
            # 🔴 R153 И-8: a «вместо» target nothing replaced stayed ON («вместо grokbuild», «kimik3free вместо
            # grokbuild вместо agy38flash»; kit «вместо kimik3» kept the paid kimik3) - except an add word, which
            # introduces the replacement («вместо agy38flash используй grokbuild» left agy38flash running).
            if mode == "subst" and ((subst_target is not None and not repl_open) or infix_from is not None):
                if kind == "add" and infix_from is None:
                    prev_sel = None
                    continue
                raise RouteError(_dangling_subst_msg(text, subst_target or infix_from))
            # 🔴 R153 И-8: a «не» with nothing after it binds the names before it only as the FIRST marker (R86,
            # «grokbuild не используй»); after another instruction («добавь codex, kimik3 не используй») it dropped
            # nobody and the paid kimik3 ran.
            if kind == "neg" and nxt != "entity":
                raise RouteError(_trailing_neg_msg(text, lt, i))
            if kind == "subst":
                role = _subst_kind(lt, i, pending_neg, prev_sel, neg_run)
                if role.startswith("refuse:"):
                    raise RouteError(_subst_refusal(text, role, lt, i, pending_neg, prev_sel))
                repl_open, infix_from, subst_target = False, None, None
                if role == "anaphora":
                    subst_target = pending_neg if pending_neg is not None else prev_sel
                elif role == "infix":
                    infix_from, resume_mode = prev_sel, mode
            elif kind == "only":
                only_seen = True
            mode = kind
            prev_sel = None
            neg_run = 0
            continue

        if mode == "subst" and infix_from is not None:
            # «Y вместо X»: X is the target. A model of Y's own channel is a swap Y already made («5.5 вместо 6.1 sol»).
            # 🔴 R153 И-8: unless Y is a GROUP that holds X - «кими вместо kimik3» kept the PAID kimik3 because it is in
            # «кими» (agy, r153i7); the family's other members replace it.
            keep = {v[1] for v in infix_from}
            group_src = len(infix_from) > 1 and len(vals) == 1
            for _t_type, t_chan, _t_model in vals:
                if t_chan in keep and not group_src:
                    continue
                _replaced(t_chan, ", ".join(sorted(keep - {t_chan})))
            mode, infix_from = resume_mode, None
            continue

        if mode == "subst":
            if subst_target is None and not repl_open:
                # "вместо 5.6 sol возьми 5.5": first entity after the marker is the target,
                # the next one is the replacement.
                subst_target = vals
                continue
            # R153 И-7: «вместо codex возьми grokbuild, agy38flash» - a THIRD entity used to become a new target that
            # nothing replaced (left as it was), while _selection_tokens counted it as chosen. It is a replacement.
            targets = [] if repl_open else subst_target
            tset = {t[1] for t in targets}
            # 🔴 R153 И-8: «вместо kimik3 возьми кими» - the target is a member of the replacing family; it is
            # replaced, not switched back on by it (the paid kimik3 ran).
            group_repl = len(vals) > 1 and len(targets) == 1
            for etype, cname, mname in vals:
                if group_repl and cname in tset:
                    continue
                same = [t for t in targets if etype == "model" and t[0] == "model" and t[1] == cname]
                if same:
                    plan[cname]["model"] = mname
                    plan[cname]["enabled"] = True
                    plan[cname].pop("_needs_replacement", None)
                    plan[cname]["why"].append("route: %s -> %s" % (same[0][2], mname))
                else:
                    plan[cname]["enabled"] = True
                    plan[cname].pop("_route_off", None)   # the route itself re-enabled it
                    if mname:
                        plan[cname]["model"] = mname
                    plan[cname]["why"].append("route: replaces %s" % ", ".join(
                        t[1] for t in (targets or last_targets)))
                selected.append(cname)
            for _t_type, t_chan, _t_model in targets:
                if any(v[1] == t_chan for v in vals) and not group_repl:
                    continue
                _replaced(t_chan, ", ".join(v[1] for v in vals if v[1] != t_chan))
            if not repl_open:
                last_targets = targets
            subst_target, pending_neg, repl_open = None, None, True
            continue

        for etype, cname, mname in vals:
            if mode == "only":
                only_list.append(cname)
                if etype == "model":
                    plan[cname]["model"] = mname
                    plan[cname]["why"].append("only: model pinned to %s" % mname)

            elif mode == "add":
                # ADDITIVE: keep whatever the default set already is and switch this one ON. The
                # point of the mode is opt-in channels - anything already enabled is unaffected, so
                # "добавь kimi" on a default run is a no-op that still prints why, rather than an
                # error. Note this does NOT set _route_off anywhere: adding a channel excludes
                # nothing, which is exactly how it differs from `only`.
                plan[cname]["enabled"] = True
                plan[cname].pop("_route_off", None)
                selected.append(cname)
                if etype == "model":
                    plan[cname]["model"] = mname
                    plan[cname]["why"].append("route: added, model pinned to %s" % mname)
                else:
                    plan[cname]["why"].append("route: added to the default set by name")

            elif mode == "neg":
                if etype == "channel":
                    plan[cname]["enabled"] = False
                    plan[cname]["_route_off"] = True   # a later flag may not quietly undo this
                    plan[cname]["why"].append("route: excluded by name")
                elif plan[cname]["model"] == mname:
                    plan[cname]["_needs_replacement"] = mname
                    plan[cname]["why"].append("route: %s refused, replacement pending" % mname)
                else:
                    plan[cname]["why"].append("route: %s refused (was not selected anyway)"
                                              % mname)

            else:
                raise RouteError(
                    # 🔴 THE MESSAGE LISTED THREE OF THE FOUR MODES AND OMITTED THE ONE THE READER
                    # MOST OFTEN WANTS. ADD has existed since R38 and this sentence never mentioned
                    # it, so «используй терра» - a natural way to ask for an opt-in channel - was
                    # refused with a list of alternatives that did not contain the right answer.
                    # A refusal is only as good as the instruction it gives.
                    "%r mentions %s but no instruction word. Say what to do with it: «только %s» "
                    "(that one and nothing else), «включая %s» / «плюс %s» (the usual set AND that "
                    "one), «не используй %s» (drop it), or «X вместо %s» (swap). A bare name is not "
                    "an instruction, and guessing between «only» and «also» is exactly the guess "
                    "that would spend money on the wrong set."
                    % (text, cname, cname, cname, cname, cname, cname))
        if mode in ("only", "add"):
            prev_sel, pending_neg = vals, None    # a chosen word ends the «не X, вместо него» anaphora
        elif mode == "neg":
            pending_neg = vals
            neg_run += 1

    # 🔴 R153 И-7: «только grokbuild, добавь agy38flash» ran grokbuild ALONE (5 of 5 r153i6 reviewers): the add switched
    # agy38flash on, the «only» pass below switched it off as «not in the 'only' list», and _selection_tokens counted
    # it as chosen. What an «add» or a replacement names in an «only» sentence is part of that «only».
    if mode == "subst" and ((subst_target is not None and not repl_open) or infix_from is not None):
        raise RouteError(_dangling_subst_msg(text, subst_target or infix_from))
    if only_list or only_seen:
        only_list += [c for c in selected if c not in only_list]
        if not only_list:
            raise RouteError("%r says «только» but leaves nothing to run: name what runs, «только X»." % text)

    if only_list:
        for c in plan:
            if c not in only_list and plan[c]["enabled"]:
                plan[c]["enabled"] = False
                plan[c]["_route_off"] = True
                plan[c]["why"].append("route: not in the 'only' list")
            elif c in only_list and not plan[c]["enabled"] and not plan[c].get("_route_off"):
                # 🔴 R153 И-6 (2026-10-16): `_route_off` here can only come from THIS route's «не/без/кроме»
                # or «вместо» - and the branch used to undo it: «только cli без codex» ran codex, «только
                # кими, не используй kimik3» ran the paid kimik3 (since 2026-08-14, when the branch below
                # was added). A member the same sentence excluded stays out of its group's «only».
                #
                # 🔴 NAMING A CHANNEL SELECTS IT, ON BOTH SELECTION PATHS. Until 2026-08-14 this
                # branch only turned channels OFF, so a route that named a default-OFF channel
                # produced "running 0 channel(s): NONE" - it removed everything else and then
                # left the one thing the human asked for still disabled. The `--only` FLAG had
                # always done the right thing (`else: plan[c]["enabled"] = True` in apply_flags),
                # so the two selection paths disagreed and only the prose one was wrong.
                #
                # Found the same day orgpt56terrapro became the first opt-in channel, which is
                # what made the gap reachable: with every channel enabled by default, "только X"
                # and "X is already on" were indistinguishable. Igor's rule - «по дефолту
                # отключена, только если явно скажут ее использовать» - is only true if saying it
                # in prose works as well as passing a flag.
                plan[c]["enabled"] = True
                plan[c].pop("_route_off", None)
                plan[c]["why"].append("route: named explicitly (overrides default-off)")

    # A refused model with no stated replacement: fall back to the next model in registry order
    # and SAY SO in the plan. Registry order is curated, so this is deterministic - but it is
    # never silent, because picking an expensive model unannounced is the exact failure mode
    # this router exists to prevent.
    for cname, p in plan.items():
        refused = p.pop("_needs_replacement", None)
        if not refused:
            continue
        alts = served_alternatives(reg, cname, refused)   # R190 И-11: never a model the registry marks retired
        if not alts:
            p["enabled"] = False
            p["_route_off"] = True
            p["why"].append("NOTE: %s refused and the registry lists no alternative - "
                            "channel disabled" % refused)
        else:
            p["model"] = alts[0]
            p["why"].append("NOTE: %s refused, no replacement named - fell back to %s "
                            "(the first listed model that is not retired)" % (refused, alts[0]))

    # R153 И-11: the independent check, after every mode has run and before anything else reads the plan.
    # R195 И-2 (2026-11-22): moved BELOW the refused-model step. It ran before it, so «не используй неон» (a single-
    # model channel refused by its MODEL word - the words R195 gave Gemini 4 Neon / Hydrogen / Carbon) still looked
    # enabled here and was refused as «would RUN agy4neon», although the step above then disabled it («the registry
    # lists no alternative»). A multi-model channel only changes its model in that step, so the guard sees the same
    # enabled set either way; a single-model one is now judged as the plan will actually run it.
    _negation_guard(text, scanned, plan, set(only_list) | set(selected), reg)
    return plan


def canon_channel(reg, name):
    """
    Map whatever the caller typed onto a registry channel name.

    The harness calls the HTTPS channel `http` internally and the registry calls it `spark`;
    SKILL.md documents `--only http` and argparse accepted it, but apply_flags did a literal
    dict lookup, so `--only http` and `--skip http` both died with `unknown channel 'http'` and
    exit 2 - two documented flags that could never work. Going through the same alias table the
    free-text router uses fixes that and makes `--skip gemini` / `--skip кодекс` work too, which
    is what anyone would expect after reading §0.1.

    Returns a LIST, because one word can legitimately name several channels: `--only agy` has to
    keep meaning "the Gemini channels" after that one channel became two, and `--skip spark` has
    to reach both Spark voices. Returning a bare string here is what would have re-created the
    `--only http` failure this function was written to fix - a documented flag dying with
    "unknown channel" the moment the thing it named stopped being exactly one entry.
    """
    if name in plan_names(reg):
        return [name]
    key = str(name).lower().replace("ё", "е")
    # ё→е on BOTH sides (R74; orgemini37flash, R73): the key was normalised and the registry
    # side was not, so an alias spelled with ё in channels.json could never match. Latent
    # today - the one ё-word in the registry («всё») ships its е-twin - but every other
    # alias-matching site in this file already normalises both sides.
    for gname, g in (reg.get("groups") or {}).items():
        if (key == gname.lower().replace("ё", "е")
                or key in [str(a).lower().replace("ё", "е") for a in g.get("aliases", [])]):
            return list(g["channels"])
    for cname, ch in reg["channels"].items():
        if key in [str(a).lower().replace("ё", "е") for a in ch.get("aliases", [])]:
            return [cname]
    # 🔴 MODEL ALIASES ARE THE LAST RESORT, AND THEY WERE MISSING ENTIRELY UNTIL R43. The free-text
    # router resolves them (`_scan` indexes model aliases too), so «только 5.6 terra» worked while
    # `--only "5.6 terra"` died with «unknown channel» - the two selection paths accepting
    # different vocabularies, which is the same defect shape as `--only http` in July and as the
    # two paths disagreeing about default-off channels in August. Named by a reviewer this round.
    # Tried LAST so a channel or group word always wins: a model name is the more specific thing
    # to say, but it must never shadow the name of a channel.
    for cname, ch in reg["channels"].items():
        for mid, mv in (ch.get("models") or {}).items():
            if key == mid.lower() or key in [str(a).lower()
                                             for a in (mv or {}).get("aliases", [])]:
                return [cname]
    raise RouteError("unknown channel %r. Channels: %s. Groups: %s. Accepted aliases: %s"
                     % (name, ", ".join(plan_names(reg)),
                        ", ".join(sorted(reg.get("groups") or {})),
                        ", ".join(sorted(
                            [a for ch in reg["channels"].values() for a in ch.get("aliases", [])]
                            + [a for g in (reg.get("groups") or {}).values()
                               for a in g.get("aliases", [])]))))


def plan_names(reg):
    return list(reg["channels"].keys())


def apply_flags(plan, reg, only=None, skip=None, sets=None):
    only = [c for name in (only or []) for c in canon_channel(reg, name)]
    skip = [c for name in (skip or []) for c in canon_channel(reg, name)]
    for spec in sets or []:
        if "=" not in spec:
            raise RouteError("--set needs channel=model, got %r" % spec)
        c, m = spec.split("=", 1)
        targets = canon_channel(reg, c)
        # A group names several channels, and one channel runs one model: `--set agy=<model>`
        # cannot mean anything except "give both of them the same model", which is precisely
        # what having two channels exists to avoid. Refuse rather than pick.
        if len(targets) > 1:
            raise RouteError("--set %s=%s names a GROUP (%s), and each channel runs exactly one "
                             "model. Name the channel: %s."
                             % (c, m, ", ".join(targets),
                                " or ".join("--set %s=%s" % (t, m) for t in targets)))
        c = targets[0]
        known = reg["channels"][c].get("models") or {}
        # R141: a model ALIAS names a listed model here too. `--set codex=6.1-sol` used to miss
        # the slug-keyed lookup below and go out «AS TYPED» as an unknown-model HYPOTHESIS - with
        # no effort clamp - although the route «только codex 6.1 sol» resolved the same word.
        key = m.strip().lower().replace("ё", "е")
        for slug, mv in known.items():
            if key in [str(a).lower().replace("ё", "е") for a in (mv or {}).get("aliases") or []]:
                m = slug
                break
        if m not in known:
            # 🔴 R90 iter 2 (2026-09-14): kind matrix. See ALLOW_ARBITRARY_MODEL_KINDS block above.
            kind = reg["channels"][c].get("kind")
            if kind in REFUSE_ARBITRARY_MODEL_KINDS:
                raise RouteError(
                    "--set %s=%s: %r is not in this channel's `models` table (known: %s), and "
                    "this channel's kind (%r) hard-codes the model handling in its CLI binary - "
                    "passing an unknown slug there typically hangs the TUI or fails opaquely, so "
                    "the router refuses rather than gamble a paid attempt on it.\n"
                    "To add %r for this channel permanently, put it in your overlay settings:\n"
                    "  python orchestrate.py --new-channel <name>:%s:%s\n"
                    "which writes a new entry to %s (survives kit updates). Pick a NAME distinct "
                    "from existing channels; the router will refuse if it collides."
                    % (c, m, m, ", ".join(known) or "(none)", kind, m, kind, m,
                       overlay_home_path()))
            if kind not in ALLOW_ARBITRARY_MODEL_KINDS:
                raise RouteError(
                    "--set %s=%s: %r is not in this channel's `models` table (known: %s), and "
                    "the router has no rule for its kind (%r) - neither network-API nor known "
                    "CLI-fixed. Refusing rather than guess which shape a vendor error will take. "
                    "Edit ALLOW_ARBITRARY_MODEL_KINDS / REFUSE_ARBITRARY_MODEL_KINDS in "
                    "routing.py once the kind's behaviour on an unknown slug is measured."
                    % (c, m, m, ", ".join(known) or "(none)", kind))
            # HYPOTHESIS path - a network vendor will 4xx if the slug does not resolve. The plan
            # carries this fact loudly BEFORE any money is spent, and --dry-run shows it free.
            plan[c]["model"] = m
            plan[c]["enabled"] = True
            plan[c]["model_hypothesis"] = True
            plan[c]["why"].append("--set %s (HYPOTHESIS)" % m)
            plan[c]["why"].append(
                "\U0001f534 model %r is NOT in this release's registry for %s - sent to the "
                "vendor AS TYPED. label / data_policy = UNKNOWN (vendor default terms apply). "
                "--dry-run shows this line for free; a paid call is the honest test - a 4xx from "
                "the vendor means the slug does not resolve at that endpoint. To persist this "
                "model past this one run, add a new channel via  python orchestrate.py "
                "--new-channel <name>:%s:%s  (writes to your overlay, survives kit updates)."
                % (m, c, kind, m))
            continue
        plan[c]["model"] = m
        plan[c]["enabled"] = True
        plan[c]["why"].append("--set %s" % m)
    # 🔴 --skip is applied AFTER --only (R74; orgemini37flash, R73): the old order ran skip
    # first, and the --only branch then re-enabled every member of a named GROUP - so
    # `--only grok --skip grok420` silently ran grok420, the flag the user typed precisely to
    # exclude it. An explicit exclusion beats an explicit inclusion in every ambiguous pair,
    # for the same reason a deny beats an allow (R57): the safe reading of a contradiction is
    # the one that does not spend.
    if only:
        for c in plan:
            if c not in only:
                plan[c]["enabled"] = False
                plan[c]["why"].append("--only excluded it")
            else:
                # 🔴 THE RESURRECTION WAS SILENT. This branch has always turned a default-OFF
                # channel back on - that is the documented opt-in path - but it wrote nothing into
                # `why`, so the one line in the plan that would have said «this channel does not
                # normally run and something asked for it» did not exist. The route path prints
                # exactly that sentence ("named explicitly (overrides default-off)"); the flag path
                # did not, and the flag path is the one an agent session uses. Same defect shape as
                # the two selection paths disagreeing on 2026-08-14, one field over: they agreed on
                # the ACTION and disagreed on the EXPLANATION, which is the half a human reads.
                if not plan[c]["enabled"] and not plan[c].get("default_enabled", True):
                    plan[c]["why"].append("--only named it explicitly (overrides default-off)")
                plan[c]["enabled"] = True
    for c in skip:
        plan[c]["enabled"] = False
        plan[c]["why"].append("--skip")
        plan[c]["_user_off"] = "--skip names it"      # R142: a fallback may not undo this
    return plan


def _group_alias_words(reg):
    """Every lowercase word that names a GROUP rather than a single channel."""
    out = set()
    for gname, g in (reg.get("groups") or {}).items():
        if gname.startswith("_") or not isinstance(g, dict):
            continue
        out.add(gname.lower())
        out.update(str(a).lower().replace("ё", "е") for a in g.get("aliases") or [])
    return out


def _selection_tokens(route, reg):
    """
    R153 И-6: the entity tokens of a route that SELECT - not the ones inside «не/без/кроме», and not the channel a
    «вместо» replaces. Unexpanded (a group token stays a group token). R153 И-7: walks the stream apply_route walks
    (_route_stream - the same function, not a copy). R153 И-8: what each «вместо» means comes from _subst_kind, the
    function apply_route asks; a pronoun's antecedent («kimik3, вместо него kimik3free») is a target, so it leaves the
    chosen list; after a prefix target an add word introduces the replacement; after an infix target the sentence's
    mode resumes.
    """
    lt = _logical_tokens(_route_stream(_voice_stream(route, _scan(route, alias_index(reg)), reg)))    # R190 И-9
    chosen = []
    mode, resume, pending_neg, prev_sel, neg_run = None, None, None, None, 0
    target_next = infix = target_held = False
    for i, (kind, vals) in enumerate(lt):
        if kind in _ROUTE_MARKERS:
            if kind == "add" and mode == "subst" and target_held:
                prev_sel = None
                continue
            target_next = infix = target_held = False
            if kind == "subst":
                role = _subst_kind(lt, i, pending_neg, prev_sel, neg_run)
                if role == "anaphora":
                    target_held = True
                    if pending_neg is None and prev_sel:
                        gone = {v[1] for v in prev_sel}
                        chosen = [v for v in chosen if v[1] not in gone]
                elif role == "infix":
                    infix, resume = True, mode
                else:
                    target_next = True
            mode, prev_sel, neg_run = kind, None, 0
            continue
        if mode == "neg":
            pending_neg, neg_run = vals, neg_run + 1
            continue
        if mode == "subst" and infix:
            infix, mode = False, resume
            continue
        if mode == "subst" and target_next:
            target_next, target_held = False, True
            continue
        target_held = False
        if mode in ("only", "add"):
            prev_sel = vals
        pending_neg = None      # a chosen word ends the «не X, вместо него» anaphora (apply_route: the same)
        chosen.extend(vals)
    for v in chosen:
        yield (None, "entity", v)


def explicitly_named(reg, route=None, only=None, sets=None):
    """
    The channels the human named BY THEIR OWN NAME - never through a group.

    🔴 THIS INFORMATION IS DESTROYED EVERYWHERE ELSE, ON PURPOSE. `canon_channel` maps a group
    word to its member channels and `_expand_groups` rewrites a group token into channel tokens,
    both of them precisely so that every downstream branch can stop caring about the difference.
    By the time a plan exists, `--only openrouter` and `--only terra` are the same object. This
    function is the one place that still knows, and it therefore has to be computed from the
    WORDS rather than recovered from the plan.
    """
    named = set()
    gwords = _group_alias_words(reg)
    for spec in sets or []:
        nm = str(spec).split("=", 1)[0].strip()
        if nm.lower().replace("ё", "е") not in gwords:
            named.update(canon_channel_safe(reg, nm))
    for nm in only or []:
        if str(nm).strip().lower().replace("ё", "е") not in gwords:
            named.update(canon_channel_safe(reg, nm))
    if route:
        # Scanned WITHOUT _expand_groups: a group token stays a group token and is not counted.
        # 🔴 R153 И-6 (2026-10-16): A NAME INSIDE AN EXCLUSION IS NOT A SELECTION. Every entity used to count,
        # so «только кими, не используй kimik3» put kimik3 here: R153 И-5's free-to-paid stop read that as
        # «the human named the paid channel» and let it through, apply_explicit_only kept a default-off
        # member alive the same way (kit 1.112.1: that sentence ran ONLY the paid kimik3).
        for tok in _selection_tokens(route, reg):
            # 🔴 BOTH ENTITY KINDS CARRY THE CHANNEL IN SLOT 1; the model id is in slot 2.
            # ('model', 'orgpt56terrapro', 'openai/gpt-5.6-terra-pro'). The first draft here read
            # slot 1 as the model id for kind=='model' and searched the registry for it, which
            # found nothing - so «Запусти все, включая Terra pro», Igor's own authorising
            # sentence, resolved the channel and then did not count it as named, and Terra
            # stayed off. Naming a channel by its MODEL is naming it MORE precisely, not less.
            if tok[2][0] in ("channel", "model"):
                named.add(tok[2][1])
    return named


def apply_explicit_only(plan, reg, named):
    """
    A channel marked `explicit_only` runs ONLY when the human named it. Never via a group.

    🔴 IGOR, R43: «Terra Pro не тестируй и он не должен запускаться, без явного ... только если
    явно назовут: Terra». `enabled: false` was ALREADY true of that channel and was not enough,
    and the gap is worth stating precisely because it is invisible from the channel's own block:
    `--only <group>` deliberately RESURRECTS a default-off channel - that is the documented
    opt-in path - and orgpt56terrapro sits in TWO groups, `openrouter` (aliases openrouter,
    опенроутер, **or**) and `openai` (aliases openai, gpt, гпт, chatgpt, чатгпт). So «--only
    openrouter», «--only gpt» or a route saying «только openrouter» would each have woken the one
    channel in this registry with a measured $12.08 runaway, and the plan would have called it an
    explicit opt-in because at that point in the pipeline it could no longer tell.

    Filtering DOWN is safe to do silently; this is not silent. The whole point of the change is
    that a word which used to include this channel now does not, and a human who typed that word
    is entitled to see the difference. Hence a line in `why` AND a warning collected for the plan.
    """
    one_voice = one_voice_groups(reg)
    for cname, p in plan.items():
        ch = reg["channels"].get(cname) or {}
        hard = bool(ch.get("explicit_only"))
        # 🔴🔴 THE SAME RULE, GENERALISED - AND IT CLOSED A MONEY BUG NOBODY HAD LOOKED FOR.
        # Testing Igor's own phrasings, «запусти только грок» resolved to TWO channels: grok420
        # (the direct xAI key) and orgrok420 (the OpenRouter twin, `enabled: false` here because
        # its `distribution` is `kit`). The group word woke a channel that exists for people who
        # do NOT have the direct key, so this machine would have paid OpenRouter's margin for a
        # second copy of an answer it was already buying directly. Same for «только mimo» and
        # «только gemini» (which also woke orgemini36flash).
        #
        # The registry already contains this exact argument - `_panels_doc` explains that a panel
        # must never resurrect, because `enabled` is what package.py flips per distribution and
        # resurrecting means «paying twice for one voice». That reasoning was written about
        # panels and never carried across to groups, which had the identical shape. Naming the
        # channel still works, in both flag and prose form; only the GROUP word stops doing it.
        off_by_default = not p.get("default_enabled", True)
        panel_excluded = p.get("_panel_excluded", False)
        if not p.get("enabled") or not (hard or off_by_default or panel_excluded):
            continue
        if cname in named:
            if not p.get("_family_named"):           # R155 И-3: the family rule already said which word named it
                p["why"].append("named directly, which is the only way to start a channel that is "
                                "off by default or excluded by the panel")
            continue
        p["enabled"] = False
        fam = [g for g, m in one_voice.items() if cname in m] if hard else []
        if fam:
            # R155 И-3: «a group cannot override» was false for these - the model's own word starts them.
            al = [str(a) for a in ((reg.get("groups") or {}).get(fam[0]) or {}).get("aliases") or []]
            p["why"].append("explicit_only: not named in this run - it starts only by the model's word (%s) or its "
                            "own name" % " / ".join([fam[0]] + [a for a in al if a != fam[0]][:1]))
        else:
            p["why"].append(("explicit_only: " if hard else "")
                            + "NOT named directly - a group cannot override "
                            + ("the panel exclusion" if panel_excluded and not off_by_default
                               else "a default-off channel"))
        reg.setdefault("_explicit_only_blocked" if hard else "_default_off_blocked",
                       []).append(cname)
    return plan


def one_voice_groups(reg):
    """
    🔴 R155 И-3 (2026-10-17): the groups whose word names ONE MODEL - {group: its cascade, in order}.

    A group whose member set equals one `_cascade_groups` entry is that model's name: the cascade already IS the
    registry's statement «one voice, several transports» (`_apply_cascade` starts one of them). Today `wonder`
    (Muse Code / Meta API / OpenRouter) and `kimi`. Derived, not declared: a flag could be set on a vendor group by
    mistake and reopen R43 (one word, several paid channels), while a cascade can only ever start one.
    """
    chans = reg.get("channels") or {}
    out = {}
    for gname, g in (reg.get("groups") or {}).items():
        if gname.startswith("_") or not isinstance(g, dict):
            continue
        members = frozenset(c for c in g.get("channels") or [] if c in chans)
        for group in reg.get("_cascade_groups") or []:
            if (isinstance(group, list) and len(group) >= 2 and members
                    and members == frozenset(c for c in group if c in chans)):
                out[gname] = [c for c in group if c in chans]
                break
    return out


def family_absent_from_panel(plan, reg, route=None, only=None, named=None, ready=None):
    """
    The channels of a GROUP the human named when the chosen panel holds NONE of that group.

    🔴 R149: «только вондер» RESOLVED TO AN EMPTY ROUND. Every Muse Wonder channel is `standard`
    and the default panel is `cheap`; R124 rightly stopped a group word from overriding the panel
    («CLI cheap» must not pull in agy31pro), so the word that names the model selected nothing
    and the run exited 2. The R124 rule is about a group ADDING standard voices to a cheap room
    that already holds its family; when the room holds no voice of that family at all, the word
    can only mean «that model», so its members count as named. Not touched: `explicit_only` and
    default-off members (they still need their own name), and any group with a member in the room
    («муза» in a cheap round = Spark alone). Members a route excluded are off, so not counted.

    🔴 R155 И-3 (2026-10-17): «WONDER ONLY WHEN NAMED». Igor: «Wonder в standart надо сделать по дефолту
    отключенным, только если явно назовут модель». The three Wonder channels became `explicit_only`, so no panel,
    default or broader group («муза», «openrouter», «cli», «все») starts them - and «только вондер» became R149's empty
    round again, one gate further down. For a group that names ONE model (`one_voice_groups`: its members are exactly
    one cascade) the `explicit_only` members count as named too - the model's own word IS naming it. The cascade still
    starts one, and the free-to-paid stop below still holds: where Muse Code is not ready, «вондер» stops and names the
    paid channels instead of running wonder10. `enabled: false` members still need their own name (nvkimik3 is off
    because NVIDIA retired the model - a family word must not wake a dead channel).
    """
    chosen = reg.get("_panel_chosen")
    if not chosen:
        return set()
    one_voice = one_voice_groups(reg)
    room = panel_members(reg, chosen)
    groups = {g: v for g, v in (reg.get("groups") or {}).items()
              if not g.startswith("_") and isinstance(v, dict)}
    said = set()
    for nm in only or []:
        w = str(nm).strip().lower().replace("ё", "е")
        for gname, g in groups.items():
            if w == gname.lower() or w in {str(a).lower().replace("ё", "е")
                                           for a in g.get("aliases") or []}:
                said.add(gname)
    if route:
        # R153 И-6: a group named inside «не/без/кроме» was «said» too - harmless while its excluded members could
        # not be picked, a false «excludes every voice» stop once exclusions hold (selftest: «не используй gemini»).
        for tok in _selection_tokens(route, reg):
            if tok[2][0] == "group":
                said.add(tok[2][1])
    out = set()
    for gname in sorted(said):
        one = gname in one_voice                     # R155 И-3: the word names one model
        members = [c for c in groups[gname].get("channels") or [] if c in plan]
        # 🔴 R153 И-3 (2026-10-15): «in the room» = a member this panel would START, not one merely
        # DECLARED on it. `panel_members` admits by the `panel` field alone, so members that ship OFF
        # (nvkimik3 after NVIDIA retired Kimi K3; kimik3free, `distribution: local`, in the kit) still
        # «held» the family, and the kit's `--only kimi` became «running 0 channel(s): NONE» (exit 2)
        # while the paid kimik3 stood by. A default-off or explicit_only member speaks only when named.
        # 🔴 R153 И-6 (2026-10-16): and a member the human NAMED starts, while one the human EXCLUDED does not
        # (`_user_off`: --skip, «не используй»). Kit 1.112.1: `--only kimi kimik3free` stopped «kimik3free will
        # not start» right after naming it; live `--only kimi --skip kimik3free` ran NOTHING (the skipped
        # member still «held» the family - the R149 empty round again).
        # R153 И-7: `--only wonder mcwonder10cont --skip mcwonder10cont` - named AND skipped - still held it (empty round).
        present = [c for c in members if not plan[c].get("_user_off") and (c in (named or ()) or (
                   c in room and plan[c].get("default_enabled", True)
                   and not (reg["channels"].get(c) or {}).get("explicit_only")))]
        if not members or present:
            continue
        chans = reg["channels"]

        def _gated(c):
            return bool((chans.get(c) or {}).get("explicit_only"))
        # R155 И-3: a one-voice group's `explicit_only` members are picked wherever they sit (in this room or out of it).
        picked = [c for c in members
                  if plan[c].get("enabled") and plan[c].get("default_enabled", True)
                  and ((plan[c].get("_panel_excluded") and not _gated(c)) or (one and _gated(c)))]
        # 🔴 R153 И-6: «will not start» includes «cannot start HERE». The cascade keeps the first READY member,
        # so on a machine without Muse Code «только вондер» passed this stop (its subscription member was
        # picked) and then ran the paid wonder10, which has no per-run ceiling. `ready` is the cascade's own
        # predicate (orchestrate._cascade_ready); a predicate that raises counts as ready, as it does there.
        verdict = {}
        for c in picked:
            try:
                verdict[c] = True if ready is None else ready(c)
            except Exception:                            # noqa: BLE001 - the cascade's rule
                verdict[c] = True
        can = [c for c in picked if verdict[c] is True]
        # 🔴 R153 И-5 (2026-10-16): A FAMILY WORD MAY NOT TURN A FREE HABIT INTO A PAID CALL IN SILENCE.
        # Kit 1.112.0: «только кими», «только кими бесплатно» and `--only kimi` started the PAID OpenRouter
        # kimik3 (≈$1.38 a run) because both free Kimi routes ship off (nvkimik3: NVIDIA retired the model;
        # kimik3free: local only). A week earlier the same words started a free Kimi; the router has no price
        # words, and the plan never said «paid». 5 of 5 reviewers who judged it (r153i3/r153i4) would stop.
        # So: when every member this rule would start is paid per call AND the family declares a free or
        # subscription member that will not start, stop and name both - unless the human named the paid
        # channel itself. A family with no non-paid route keeps R149 (Wonder: its subscription member is
        # picked too, so the round goes on and the paid members say PAID in their plan line).
        def _idle_why(c):
            p, ch = plan[c], chans.get(c) or {}
            return "%s (%s, %s)" % (c, ch.get("cost"),
                                    "you excluded it in this run: %s" % p["_user_off"] if p.get("_user_off")
                                    else "starts only by its own name" if ch.get("explicit_only") and not one
                                    else "not ready here: %s" % (verdict[c] if isinstance(verdict[c], str)
                                                                 and verdict[c] else "its key or CLI is missing")
                                    if c in verdict and verdict[c] is not True
                                    else "off in this install" if not p.get("enabled")
                                    else "off by default" if not p.get("default_enabled", True)
                                    else "not on the %r panel" % chosen)
        # 🔴 R153 И-6: once an exclusion inside «только <family>» holds, the human can exclude every voice of the
        # family that could start; that used to be an unexplained «running 0 channel(s)». Say which and why.
        # R189 И-2: «can» rather than «picked» - where wokey.ai is not set up, kit «только кими, не используй kimik3»
        # picked wkkimik3 (not ready) and ran it into its preflight: a dead round instead of this stop.
        if not can and any(plan[c].get("_user_off") for c in members):
            raise RouteError(
                "%r names a family, and this run excludes or leaves off every voice of it that could start in "
                "the %r round: %s. Nothing of %r would run - drop the word, or name a member that can run here."
                % (gname, chosen, "; ".join(_idle_why(c) for c in members), gname))
        # R200: a plan channel (agy, codex, ... - is_subscription_channel) is not spend per call; its «mid» cost used
        # to make kit «только неон» stop once Neon's voice gained a seat that is off there
        paid_all = [c for c in picked if (chans.get(c) or {}).get("cost") not in _NON_PAID_COSTS
                    and not is_subscription_channel(chans.get(c))]
        paid = [c for c in can if c in paid_all]
        idle = [c for c in members if c not in can and (chans.get(c) or {}).get("cost") in _NON_PAID_COSTS]
        # R197 И-2: a voice whose group says so (opus47voice - the operator 2026-11-27: «если есть подписка, то пусть
        # работает в приоритете через подписку ... а если нету, то уже opencode cli») gives its paid seat when the
        # subscription member is CERTAIN not to run on this machine (a NotOffered verdict: not signed in with a
        # subscription) - never when it is only off, refused today or out of its limit.
        if ((reg.get("groups") or {}).get(gname) or {}).get("paid_seat_when_not_offered"):
            idle = [c for c in idle if not isinstance(verdict.get(c), NotOffered)]
        # R190 И-9 (2026-11-28): a voice whose group says `paid_steps_ordered` (qwen - the operator's R189 kit order: the
        # Qwen Code CLI subscription, then wokey.ai, then OpenRouter) runs its paid steps where the subscription CLI
        # cannot start here (its CLI or login is missing); the cascade's plan line names the copy and says PAID.
        ordered = bool(((reg.get("groups") or {}).get(gname) or {}).get("paid_steps_ordered"))
        if can and len(paid) == len(can) and idle and not set(paid) <= set(named or ()) and not ordered:
            raise RouteError(
                "%r names a family whose free/subscription voices will not start here: %s. The only %s voice "
                "this %r round would start is PAID per call: %s. A family word never switches you from free to "
                "paid in silence - to pay for it, name the channel (--only %s); to stay free, switch a free "
                "member on." % (gname, "; ".join(_idle_why(c) for c in idle), gname, chosen,
                                ", ".join(_paid_label(c, plan, chans) for c in paid), ",".join(paid)))
        for c in picked:
            out.add(c)
            plan[c]["_family_named"] = gname
            if one and _gated(c):
                said_why = ("%r names one model, whose channels start only when named, so the model's word named this "
                            "channel (R155)" % gname)
            else:
                said_why = "the %r panel holds no %r voice, so naming the family named this channel (R149)" % (
                    chosen, gname)
            plan[c]["why"].append(said_why + ((" - " + _paid_label(c, plan, chans)) if c in paid_all else ""))
    return out


# R153 И-5: costs that never bill a key per call. Everything else (cheap, mid, metered, expensive) does.
_NON_PAID_COSTS = frozenset(("free", "subscription"))


def _paid_label(c, plan, chans):
    """«kimik3 is PAID per call (metered, stops at $3 a run)» - the spend guard's ceiling when it has one."""
    sg = (plan[c].get("spend_guard") or {}).get("max_usd_per_review")
    return "%s is PAID per call (%s, %s)" % (c, (chans.get(c) or {}).get("cost"),
                                             "stops at $%s a run" % sg if sg else "no per-run spend ceiling")


# R158 И-2: the billing path of an opencode channel, from its model's PROVIDER (the prefix before the first «/») and the
# registry's `cost` - never from the kind. Five lines (the plan's tier note and web line, the preflight, the call log,
# the --ask header) said «free model, no API key» for EVERY opencode channel: true for opencode Zen's free models,
# false for the OpenCode Go plan and for a provider of the user's own opencode config (R158 И-1: 13 wokey.ai channels,
# per token, printed as free on the one screen read before money moves). A missing `cost` reads «billing UNKNOWN»,
# never free (panel r158i1, codex: «Missing or contradictory metadata means billing UNKNOWN, never implicitly free»).
def _opencode_where(model, oc_key=None):
    """Who serves an opencode model: opencode Zen, the OpenCode Go plan, opencode's own provider with a key this
    harness copies in (a channel's `oc_key`, R168), or a provider of the user's opencode config."""
    m = str(model or "")
    prov = m.split("/", 1)[0] if "/" in m else ""
    if prov == "opencode":
        return "opencode Zen (opencode's infrastructure)"
    if prov == "opencode-go":
        return "the OpenCode Go plan (opencode's infrastructure)"
    if prov and isinstance(oc_key, dict) and oc_key.get("env") and oc_key.get("from"):
        # R168 И-4 (open item (a) of И-3): ocstep5previewnv's preflight said «the provider 'nvidia' of YOUR opencode
        # config (its endpoint and key are set there)»; it is opencode's own nvidia/ provider, and its key is the one
        # call_opencode copies into the child env (_opencode_child_env) - the user's opencode config holds neither.
        return ("opencode's own provider %r, with the key %s that this harness copies from %s into the opencode "
                "child only" % (prov, oc_key["env"], oc_key["from"]))
    if prov:
        return "the provider %r of YOUR opencode config (its endpoint and key are set there)" % prov
    return "an opencode provider (the model has no provider prefix)"


def opencode_billing(model, cost, oc_key=None):
    """One phrase: how an opencode channel's call is paid. Shared by the plan (here) and orchestrate's lines."""
    m = str(model or "")
    prov = m.split("/", 1)[0] if "/" in m else ""
    if prov == "opencode-go":
        return "OpenCode Go plan (opencode's own login), counted against the plan's limits"
    if prov == "opencode" and cost == "free":
        return "free model, no API key"
    where = _opencode_where(model, oc_key)
    if cost == "free":
        return "free per the registry's cost - %s" % where
    if cost == "subscription":
        return "a subscription per the registry's cost - %s" % where
    if cost:
        return "PAID per call (cost %s) - %s" % (cost, where)
    return "billing UNKNOWN (no cost in the registry) - %s" % where


def ask_voice_label(cost):
    """The --ask header beside every voice after the first: «free second voice» only when that voice's cost is free."""
    if cost == "free":
        return "free second voice"
    if cost == "subscription":
        return "second voice, on a subscription"
    if cost:
        return "second voice, PAID per call (cost %s)" % cost
    return "second voice, billing unknown"


def apply_panel(plan, reg, panel):
    """
    Narrow the plan to one panel. FILTERS DOWN ONLY - it never enables a channel.

    🔴 THE ASYMMETRY WITH `--only` IS THE WHOLE POINT. `--only` resurrects a default-off channel
    by design; a panel must not, because `enabled` is precisely the field package.py flips when
    it generates the kit. A panel that could enable would mean `--panel cheap` runs the direct
    vendor channels in a kit where the user has no such keys, and runs the OpenRouter twins here
    where the direct ones are already running - paying twice for one voice. So this loop only
    ever turns things OFF, and a channel already off stays off with no extra `why` line, because
    the reason it is off is the one that was already recorded.
    """
    members = panel_members(reg, panel)
    for c, p in plan.items():
        if p["enabled"] and c not in members:
            p["enabled"] = False
            p["_panel_excluded"] = True
            p["why"].append("outside the %r panel (this channel is declared %r)"
                            % (panel, p.get("panel")))
    return plan


def _excluded_by_name(p):
    """R153 И-8: the human dropped this channel itself - by name, as a «вместо» target, or with --skip - not merely
    left it out of an «only» list (that is _user_off too)."""
    return p.get("_user_off") == "--skip names it" or any(
        str(w).startswith(("route: excluded by name", "route: replaced by")) for w in p.get("why") or [])


def _twins_of_excluded(plan, reg, named):
    """
    🔴 R153 И-8 (2026-10-17): A REPLACED TRANSPORT KEPT ITS VOICE THROUGH A PAID TWIN, AND AN EXCLUDED ONE SAID NOTHING.
    «codex вместо agy38flash» on the cheap panel ran codex AND orgemini38flash (OpenRouter, metered): both Gemini
    transports sit in the cheap room, the cascade keeps one, and with agy38flash off nothing was left to choose
    between - the voice the human had just replaced came back on a paid transport, with no why at all (found
    following the r153i7 panel's S5 input: `runs/r153-t107-kimi-mimo/i8/route_probe2_i8.py`). A «вместо» target
    takes its PAID later twins with it unless they are named themselves. A plain exclusion («не используй
    agy38flash», `--skip agy38flash`) keeps the cascade's design - one voice, the next transport carries it, as when
    agy is not installed (routing table: «--skip cli», «--skip codex agy») - but the twin's plan line now says why it
    runs and that it is PAID per call. Free and subscription twins take the voice either way.
    """
    chans = reg["channels"]
    for group in reg.get("_cascade_groups") or []:
        if not isinstance(group, list) or len(group) < 2:
            continue
        members = [c for c in group if c in plan]
        gone = [c for c in members if _excluded_by_name(plan[c])]
        if not gone:
            continue
        # 🔴 R153 И-12 (r153i11 agy AC): a REPLACED member takes EVERY paid twin, earlier ones too - «grokbuild вместо
        # orspark13cont» with the Go / free Spark not ready ran the paid spark13cont, which sits BEFORE orspark13cont.
        repl_all = [g for g in gone if any(str(w).startswith("route: replaced by") for w in plan[g].get("why") or [])]
        for c in members:
            if c in gone or not plan[c]["enabled"] or c in (named or ()) or plan[c].get("_user_off"):
                continue
            if (chans.get(c) or {}).get("cost") in _NON_PAID_COSTS:
                continue
            # 🔴 R153 И-11: EVERY gone member before c counts, not gone[0]. «grokbuild вместо wonder10» with
            # `--skip mcwonder10cont` ran the paid orwonder (gone[0] was only skipped); the same for kimik3 and
            # orspark13cont (r153i9 Grok G10, MiMo Flash F3, agy A-Q2-1).
            before = [g for g in gone if members.index(g) < members.index(c)]
            repl = repl_all
            if repl:
                plan[c]["enabled"] = False
                plan[c]["why"].append(
                    "cascade: %s is replaced in this run, so its twin does not take its place - %s; name %s to "
                    "start it" % (repl[0], _paid_label(c, plan, chans), c))
            elif before:
                plan[c]["why"].append("cascade: %s is excluded in this run, so its twin %s carries this voice - %s"
                                      % (", ".join(before), c, _paid_label(c, plan, chans)))
    return plan


def _apply_cascade(plan, reg, ready=None, named=None):
    """
    For each cascade group, keep one enabled member; disable the rest.

    Three transports to one model are not three voices — they are one voice with
    fallback. The order in each group is cheapest/free first, mirroring --ask.

    `ready(name)` says whether a member can run on THIS machine: True, or a short reason it
    cannot (its key, its CLI). orchestrate.py passes it (_cascade_ready); the first ready member
    wins, and when none is ready the first one runs, so that its own preflight names what is
    missing. Without `ready` (routing.py on its own, the selftest tables) registry order decides.

    🔴 R140 И-3: from v1.48.0 (2026-09-04) to v1.102.0 a ready-aware copy of this function lived
    in orchestrate.py and NOTHING called it, while this one - the live one - never asked. A
    machine without NVIDIA's key ran nvkimik3 into its refusal and silenced kimik3free, and the
    selftest was green because it tested the dead copy (3 of 3 panel reviewers). One
    implementation, here. A callback that raises counts as ready (the old behaviour), so a bad
    predicate cannot empty a panel.
    """
    for group in reg.get("_cascade_groups") or []:
        if not isinstance(group, list) or len(group) < 2:
            continue
        members = [c for c in group if c in plan and plan[c]["enabled"]]
        if len(members) <= 1:
            continue
        verdict = {}
        for c in members:
            try:
                verdict[c] = True if ready is None else ready(c)
            except Exception:                            # noqa: BLE001 - see the docstring
                verdict[c] = True
        # 🔴 R189 И-2 (2026-11-17): A MEMBER THE HUMAN NAMED BY ITS OWN NAME WINS OVER AN EARLIER READY ONE. With wokey.ai
        # ready, «стандартная панель, добавь кими опенроутер» ran wkkimik3 and dropped the OpenRouter copy the words asked
        # for (likewise orglm53 -> wkglm53, qwen38max -> qwen38maxcli, orspark12cont -> ocspark12go): a route that names
        # one transport of a voice chose that transport (R153 И-6: «a member the human NAMED starts»). `named` never holds
        # a member reached through a group word alone (explicitly_named), and a family word adds every member it picks.
        winner = next((c for c in members if c in (named or ()) and verdict[c] is True), None)
        displaced = []
        if winner is not None:
            displaced = [c for c in members[:members.index(winner)] if verdict[c] is True]
        else:
            winner = next((c for c in members if verdict[c] is True), None)
        if winner is None:
            # R181 И-4: nothing is ready - a member refused only TODAY keeps the voice, so apply_quota_skip leaves it out
            # with its [skip] line until 00:00 UTC (as before R181 И-4), rather than a member that would fail at start
            winner = next((c for c in members if isinstance(verdict[c], _RefusedToday)), members[0])
        unready = [c for c in members[:members.index(winner)] if verdict[c] is not True]
        chans = reg.get("channels") or {}
        lacks = "; ".join("%s: %s" % (c, verdict[c] if isinstance(verdict[c], str) and verdict[c]
                                      else "its key or CLI is missing") for c in members if verdict[c] is not True)
        if verdict[winner] is not True:
            # R168 И-3 (D4): nothing in this group can run here - the voice that runs says what each member lacks, so
            # the plan names what would bring the voice back (a kit install without opencode or a key).
            plan[winner]["why"].append(("cascade: no member of this group can run here today (%s); %s keeps this "
                                        "voice for the day's refusal rule" if isinstance(verdict[winner], _RefusedToday)
                                        else "cascade: no member of this group is ready here (%s); %s runs first so "
                                        "that its preflight says it") % (lacks, winner))
        if unready and (chans.get(winner) or {}).get("cost") not in _NON_PAID_COSTS:
            # R153 И-11: «добавь kimik3free» where it is not ready ran the paid kimik3 and no line said PAID (r153i9
            # MiMo Pro P4; old). 🔴 R153 И-12 (r153i11 agy AB): a line is not a choice - the family word already
            # STOPS here (R153 И-5); a member the human named by its own name stops too, unless the winner is named.
            asked = [c for c in unready if c in (named or ())]
            if asked and winner not in (named or ()):
                raise RouteError(
                    "%s is named in this route but not ready here (%s), and its voice would go to %s, which is PAID "
                    "per call (%s). Name %s to pay for it, or leave %s out." % (
                        ", ".join(asked), verdict[asked[0]] if isinstance(verdict[asked[0]], str) else "not ready",
                        winner, (chans.get(winner) or {}).get("cost"), winner, ", ".join(asked)))
            plan[winner]["why"].append("cascade: %s not ready here, so %s carries this voice - %s"
                                       % (", ".join(unready), winner, _paid_label(winner, plan, chans)))
        if displaced:
            plan[winner]["why"].append(
                "cascade: you named %s, so it carries this voice instead of %s (ready here)%s"
                % (winner, ", ".join(displaced), (" - " + _paid_label(winner, plan, chans))
                   if (chans.get(winner) or {}).get("cost") not in _NON_PAID_COSTS else ""))
        for c in members:
            if c == winner:
                continue
            plan[c]["enabled"] = False
            if c in displaced:
                plan[c]["why"].append("cascade: %s is named in this route, so it carries this voice (same model)"
                                      % winner)
            elif verdict[c] is not True and members.index(c) < members.index(winner):
                plan[c]["why"].append(
                    "cascade: not ready here (%s), so %s runs instead (same model)"
                    % (verdict[c] if isinstance(verdict[c], str) and verdict[c]
                       else "its key or CLI is missing", winner))
            elif verdict[winner] is not True:
                # R140 И-4 (MiMo Pro): «X takes priority» hid that nothing here is ready.
                plan[c]["why"].append(
                    "cascade: no member of this group is ready here, so %s runs first and its "
                    "preflight says what is missing (same model) - %s" % (winner, lacks))
            else:
                plan[c]["why"].append("cascade: %s takes priority (same model)" % winner)
    return plan


def _twin_only_gate(plan, reg, ready=None, named=None):
    """
    🔴 R168 И-4 (panel r168i3, nvglm53flash Q2; measured on the built kit, runs/r168-free-api-fallback/i4/plan_probe_i4.py):
    THE PAID MIMO COPY STARTED ON A MACHINE WITH OPENCODE. ormimo26flash (OpenRouter, metered) exists for a kit install
    without the opencode CLI (Igor 2026-10-23 «для mimo вариант в»). On a machine with opencode and every key,
    `--only openrouter`, `--skip ocmimo26flashfree`, `--skip opencode` and «не использовать opencode» all ran it - on a
    Zen-refused day too, which is paying around an exhausted free allowance (the hard rule). R153 И-8's «a plain
    exclusion: the next transport carries the voice, PAID line» is right for a twin that is merely another transport;
    a channel with `twin_only: true` is a stand-in for an install that LACKS its free twin, so it runs only when no
    free (or subscription) member before it in its cascade group can run on this machine - whatever this run selects,
    excludes or refuses - or when it is named by its own name. Without `ready` (routing.py alone, the selftest tables)
    every member counts as able to run, so the paid copy stays off.

    🔴 R181 И-4 (2026-11-15; the operator's order «по подписке opencode go, а если не работает подписка, то fallback на
    free, а если не работает free, то оплата по api» and his word of the same day «модели очень дешёвые, ничего
    страшного»): two members no longer count as able to run. (1) A member SWITCHED OFF in this install (`enabled`
    false, past `valid_through`, or `explicit_only`) that this run does not name never carries the voice - kit 1.121.0
    counted ocdeepseekv41flashfree (off since the operator's 2026-10-30 word) on every machine with opencode, so a
    machine with neither the Go plan nor an NVIDIA key had NO DeepSeek voice (kit world W3). (2) A member whose free
    allowance was REFUSED earlier today is not ready today (resolve folds `quota_skips` into `ready`), so on a refused
    day the paid copy carries the voice - in round the refusal already started it (R172 / R181 И-2), and the next round
    of the same day used to lose the voice. KEPT: an exclusion or a selection of this run is not «cannot run» - with a
    free twin that can run here, `--skip <it>`, `--only openrouter` or «без opencode» still never start the paid copy.
    """
    chans = reg.get("channels") or {}
    for group in reg.get("_cascade_groups") or []:
        if not isinstance(group, list):
            continue
        for c in group:
            if (c not in plan or not plan[c]["enabled"] or c in (named or ())
                    or (chans.get(c) or {}).get("twin_only") is not True):
                continue
            free = [m for m in group[:group.index(c)] if (chans.get(m) or {}).get("cost") in _NON_PAID_COSTS]
            off_here = [m for m in free if m not in (named or ()) and not _switched_on(chans.get(m) or {})]
            can = []
            for m in free:
                if m in off_here:                        # R181 И-4 (1): switched off here, never this voice
                    continue
                try:
                    v = True if ready is None else ready(m)
                except Exception:                        # noqa: BLE001 - a bad predicate keeps the paid copy off
                    v = True
                if v is True:
                    can.append(m)
            if can:
                plan[c]["enabled"] = False
                plan[c]["why"].append(
                    "twin_only: %s is the PAID copy for a machine where %s cannot run; %s can run here, so %s does not "
                    "take this voice when that one is left out of the run (excluded or not selected) - "
                    "name %s to pay for it" % (c, " / ".join(m for m in free if m not in off_here), can[0], c, c))
            elif off_here:
                plan[c]["why"].append(
                    "twin_only: %s %s switched off in this install, so %s not hold this PAID copy back (R181 "
                    "И-4)" % (" / ".join(off_here), "is" if len(off_here) == 1 else "are",
                              "it does" if len(off_here) == 1 else "they do"))   # R211-2: «they does» with two
    return plan


def _switched_on(ch):
    """R181 И-4: True when this install lets the channel run without its own name - `enabled`, not past
    `valid_through`, not `explicit_only`. A member that fails this carries no voice unless a run names it."""
    return bool(ch.get("enabled", True)) and not _valid_through_expired(ch) and not ch.get("explicit_only")


class _RefusedToday(str):
    """R181 И-4: the `ready` verdict of a member whose quota group was refused earlier today - a reason like any other,
    which _apply_cascade tells from a missing key or CLI by its TYPE (a member that can run tomorrow)."""


class NotOffered(str):
    """R193 И-2 (2026-11-23): the `ready` verdict of a channel whose own CLI, asked on this machine, does not offer its
    model (orchestrate._agy_model_problem: `agy models`). Unlike a missing key - which still starts a NAMED channel, to
    fail in its preflight - this one is certain and is known before anything is spent, so apply_not_offered_gate keeps
    the channel out even when named, says why in the plan, and lets its fallback take the seat."""


def _same_model(a, b):
    """R193 И-2: do two transports' ids name one model? Each vendor spells it its own way - measured on the cascade
    pairs of both panels 2026-11-23: `nvidia/nemotron-3-ultra-550b-a55b` / `...-a55b:free`, `opencode-go/mimo-v2.6-flash`
    / `opencode/mimo-v2.6-flash-free`, `opencode-go/muse-spark-1.2-contributor` / `meta/muse-spark-1.2-contributor`.
    The provider path, `#variant` and a `free` part are dropped; the rest, split on `-` / `:`, must agree, one list
    allowed to extend the other. `gpt-5.6-sol` (the operator's codex) vs `gpt-6.1-sol` (its cascade copy) differ."""
    def parts(m):
        key = str(m or "").split("#", 1)[0].rsplit("/", 1)[-1].strip().lower()
        return [t for t in re.split(r"[-:]", key) if t and t != "free"]
    x, y = parts(a), parts(b)
    n = min(len(x), len(y))
    return bool(n) and x[:n] == y[:n]


def apply_not_offered_gate(plan, reg, ready):
    """R193 И-2 (2026-11-23): a voice whose CLI does not offer its model is not started - named or not - and the plan
    says so before anything is spent. The 2026-11-19 audit: a voice the registry knew was dead was planned as a normal
    [RUN] and failed in 22 s; R195's Gemini 4 Carbon (not on the operator's Antigravity plan) and Gemini 4 Neon for a
    kit user whose plan lacks it are the same class. The channel's registry `fallback` - which would have started
    after the failure anyway - starts in its place when it can run here (_fallback_off's checks). Runs after the
    cascade (a NotOffered member already lost its cascade) and before apply_fallback. Records
    `reg["_not_offered"] = {channel: reason}` for format_plan; raises RouteError when nothing is left to run."""
    reg["_not_offered"] = {}
    if ready is None:
        return plan
    was_on = [c for c, p in plan.items() if p.get("enabled")]
    for c in was_on:
        try:
            v = ready(c)
        except Exception:                                # noqa: BLE001 - the cascade's rule: a raise counts as ready
            continue
        if not isinstance(v, NotOffered):
            continue
        p = plan[c]
        p["enabled"] = False
        p.setdefault("why", []).append("NOT started: %s" % v)
        reg["_not_offered"][c] = str(v)
    for c in sorted(reg["_not_offered"]):
        fb = ((reg.get("channels") or {}).get(c) or {}).get("fallback")
        if fb and fb in plan and _fallback_off(plan, reg, c, fb, ready) is None:
            plan[fb]["enabled"] = True
            plan[fb]["_seat_for"] = c
            plan[fb].setdefault("why", []).append("runs in place of %s (%s)" % (c, reg["_not_offered"][c]))
    if was_on and not any(p.get("enabled") for p in plan.values()):
        raise RouteError("nothing left to run: %s. Nothing was spent." % "; ".join(
            "%s - %s" % (c, r) for c, r in sorted(reg["_not_offered"].items())))
    return plan


def _quota_ready(ready, reg, skips, named):
    """R181 И-4 (2026-11-15): the cascade's `ready` with today's quota refusals folded in (`skips` from quota_skips):
    a member of a group refused earlier today is not ready today unless this run names it (R157: a name still starts
    it). The cascade then hands the voice to the next transport of the same model - a free one first, else the paid
    copy, which _twin_only_gate now lets through - and a Go voice whose free fallback was refused goes on to its paid
    step (apply_fallback). The same verdict the round itself reaches: a refusal in round starts the paid copy at once
    (R172 / R181 И-2), and until 1.121.0 the next round of that day had no voice of the model at all. Without `skips`
    the predicate is `ready` itself."""
    if not skips:
        return ready

    def _r(c):
        try:
            base = True if ready is None else ready(c)
        except Exception:                                # noqa: BLE001 - the cascade's rule: a raise counts as ready
            base = True
        g = quota_group(reg, c)
        if base is True and g in skips and c not in (named or ()):     # its CLI and key are here; only today refuses
            return _RefusedToday("its quota group «%s» was refused earlier today (provider.quota), until 00:00 UTC; "
                                 "name it to run it anyway" % g)
        return base
    return _r


def same_voice(reg, name):
    """The channels that carry `name`'s model over another transport: its cascade group(s)."""
    out = []
    for group in reg.get("_cascade_groups") or []:
        if isinstance(group, list) and name in group:
            out += [c for c in group if c != name and c not in out]
    return out


# R142 И-2: a failed channel with fewer bytes of text than this has NO ANSWER, so its fallback runs;
# orchestrate.SUBSTANTIAL_BYTES is the same number (selftest pins them equal).
SUBSTANTIAL_BYTES = 2000

# R186: a stopped run of these kinds keeps its streamed text - the agent's narration between tool calls - so one
# stopped before its end marker has no answer, whatever its size; orchestrate.TIMEOUT_CUT_KINDS is the same tuple
# (selftest pins them equal).
TIMEOUT_CUT_KINDS = ("opencode", "mimocli")


def _replaced_twin(plan, reg, fb):
    """R153 И-13 (G10): (the member of fb's cascade group that THIS route replaced, its why) or (None, "").

    Since И-12 a replaced member takes every PAID twin with it (_twins_of_excluded), but that rule
    marks only channels that were ON: mimov26flash is off in the registry (it exists as mimov26pro's
    run-time fallback), so «X вместо ocmimo26flashfree» never touched it and apply_fallback armed it.
    A plain exclusion keeps the cascade (the plan prints the fallback with its cost) - only «вместо».
    """
    for group in reg.get("_cascade_groups") or []:
        if not isinstance(group, list) or fb not in group:
            continue
        for m in group:
            s = plan.get(m) or {}
            if m == fb or not s.get("_user_off"):
                continue
            rep = [str(w) for w in (s.get("why") or []) if "replaced by" in str(w)]
            if rep:
                return m, "; ".join(rep)
    return None, ""


def apply_fallback(plan, reg, ready=None):
    """
    R142: arm each RUNNING channel's run-time `fallback` (channels.json), or record why it is off.

    Not a cascade. _apply_cascade picks ONE transport for ONE model before the round; a fallback
    is ANOTHER model that orchestrate.py runs once AFTER the round, and only for a channel that
    ended with no usable answer. Igor 2026-10-04: MiMo 2.6 Flash for MiMo 2.6 Pro, whose
    40-minute timeouts lost whole rounds (E-137). The verdict goes into the slot as
    `fallback = {"channel": name, "off": None | reason}`, so the printed plan and the dispatcher
    read ONE answer. Off when the fallback is not in this registry, already runs as its own voice,
    was excluded by the human in this run (--skip, a route; `--only` does not exclude it, because
    `--only mimov26pro` still wants a MiMo answer), or cannot run here (`ready`, the cascade's
    predicate). Whether its VOICE already answered is a run-time question: orchestrate.py asks it
    of same_voice() after the round. Also off when this route REPLACED a member of the fallback's
    cascade group (R153 И-13, G10: «grokbuild вместо ocmimo26flashfree» left the METERED mimov26flash
    armed for mimov26pro - the voice the sentence replaced would have come back, paid).
    """
    chans = reg.get("channels") or {}
    for cname, p in plan.items():
        fb = (chans.get(cname) or {}).get("fallback")
        p.pop("fallback", None)
        if not fb or not p.get("enabled"):
            continue
        p["fallback"] = {"channel": fb, "off": _fallback_off(plan, reg, cname, fb, ready)}
        # R163 И-3 (2026-10-22) took out an opt-in chain (`fallback_depth`) that had no registry user and three defects
        # its panel found (a link's answer reported one link at a time, chain lines with no timeout, `fallback_depth`
        # 0 / "2" silently 1). R181 И-2 (2026-11-15) adds ONE second link for ONE order - the operator: «Модели по
        # дефолту делает по подписке opencode go, а если не работает подписка, то fallback на free, а если не работает
        # free, то оплата по api»: a SUBSCRIPTION voice whose fallback is a FREE copy of the same model gets that free
        # copy's own fallback - a PAID copy of the same model - as `then`. No knob and no depth: `then` is one dict,
        # the plan prints it with its timeout, and the second link's own fallback is never read (never a third).
        if not p["fallback"]["off"]:
            nxt = _second_link(plan, reg, cname, fb, ready)
            if nxt:
                p["fallback"]["then"] = nxt
        elif not _fallback_off(plan, reg, cname, fb, None):
            # R181 И-4 (2026-11-15): the first link is off ONLY because it cannot run on this machine (its key or CLI
            # is missing, or its free allowance was refused earlier today) - the operator's order goes on to its paid
            # step («если не работает free, то оплата по api»; «модели очень дешёвые, ничего страшного»). Kit 1.121.0
            # considered a second link only after its first link RAN, so nothing followed a failed Go voice on a
            # machine without an NVIDIA key (W7) or on a refused day. The paid copy becomes the fallback itself,
            # printed with the skipped step before anything is spent; still never a third. A first link the human
            # excluded, or one that runs as its own voice, keeps its OFF line (no promotion).
            nxt = _second_link(plan, reg, cname, fb, ready)
            if nxt and not nxt.get("off"):
                p["fallback"] = {"channel": nxt["channel"], "off": None,
                                 "skipped": {"channel": fb, "why": p["fallback"]["off"]}}
    return plan


# R181 И-2: the one order in which a fallback takes a second step - (primary, first link); the second link is PAID.
SECOND_LINK_ORDER = ("subscription", "free")


def same_model(reg, a, b):
    """R181 И-2: True when channel `b` carries channel `a`'s model - `a`'s cascade group (same_voice), or `b` declares
    `same_model_as` naming `a` or a member of `a`'s group: an operator's own transport of the model that the shipped
    cascades cannot list (his DeepSeek API copy through opencode, overlay-only)."""
    if b in same_voice(reg, a):
        return True
    decl = ((reg.get("channels") or {}).get(b) or {}).get("same_model_as")
    return bool(decl) and (decl == a or decl in same_voice(reg, a))


def _second_link(plan, reg, cname, fb, ready):
    """R181 И-2: {"channel": the second link, "off": None | reason} for `cname`, whose first link `fb` is armed, or None
    when the order is not the operator's (SECOND_LINK_ORDER, then a paid channel) or a step changes the model."""
    chans = reg.get("channels") or {}
    fb2 = (chans.get(fb) or {}).get("fallback")

    def cost(n):
        return (chans.get(n) or {}).get("cost")
    if (not fb2 or (cost(cname), cost(fb)) != SECOND_LINK_ORDER or not cost(fb2) or cost(fb2) in _NON_PAID_COSTS
            or not same_model(reg, cname, fb) or not same_model(reg, fb, fb2)):
        return None
    if fb2 == cname:
        return {"channel": fb2, "off": "it is the channel the first link stands in for (no cycle)"}
    return {"channel": fb2, "off": _fallback_off(plan, reg, cname, fb2, ready)}


def _fallback_off(plan, reg, cname, fb, ready):
    """Why `fb` cannot run as a run-time fallback for `cname` in this plan, or None. R142's checks, in their order
    (a helper since R163; the chain links it also served left in R163 И-3)."""
    chans = reg.get("channels") or {}
    rmember, rwhy = _replaced_twin(plan, reg, fb)
    if fb not in chans or fb not in plan:
        return "%s is not in this registry" % fb
    if fb == cname:
        return "a channel cannot be its own fallback"
    if plan[fb].get("enabled"):
        return "%s already runs in this round as its own voice" % fb
    if plan[fb].get("_user_off"):
        return "%s is excluded in this run (%s)" % (fb, plan[fb]["_user_off"])
    if rmember:
        return "%s is the same model as %s, which this route replaced (%s)" % (fb, rmember, rwhy)
    if ((chans.get(fb) or {}).get("spend_guard") or {}).get("requires_ack"):
        return "%s needs --accept-spend (its spend_guard), which a fallback never asks for" % fb
    if ready is not None:
        try:
            verdict = ready(fb)
        except Exception:                                # noqa: BLE001 - same rule as the cascade
            verdict = True
        if verdict is not True:
            return "%s cannot run here (%s)" % (fb, verdict if isinstance(verdict, str)
                                                and verdict else "its key or CLI is missing")
    return None


# R157 И-2 (2026-10-19): opencode's free models (opencode/...-free) behave as ONE daily allowance of requests per network
# address - measured 2026-10-18/19 (five refused together at 23:23Z, two of them never used from that machine, all
# answering at 00:01Z), not published: Zen's own limiter left the public repository on 2026-10-11. The registry marks
# such channels with one `quota_group`. After a `provider.quota` from any member orchestrate.py writes the UTC date into
# a state file OUTSIDE the skill tree (an update replaces the tree; the file is this machine's and never ships), and
# every later round of that UTC day leaves the group out at plan time with the reason and the hours left, instead of
# starting voices that die in 8 s (panels E-256). A channel named in the run still starts (another network, a vendor
# change); an answer from a member clears the date.
QUOTA_STATE_ENV = "MODEL_ORCH_QUOTA_STATE"
QUOTA_STATE_NAME = "model-orchestration.quota-state.json"


def quota_group(reg, name):
    """The channel's `quota_group` (channels.json), or None."""
    g = ((reg.get("channels") or {}).get(name) or {}).get("quota_group")
    return g if isinstance(g, str) and g.strip() else None


def quota_state_path():
    """Where a quota group's refusal is remembered: beside the local overlay, outside the skill tree.
    MODEL_ORCH_QUOTA_STATE overrides it ("" or "off": never read or written); the selftest points it into its temp world."""
    v = os.environ.get(QUOTA_STATE_ENV)
    if v is not None:
        return None if v.strip().lower() in ("", "off") else v
    return os.path.join(os.path.expanduser("~"), ".claude", QUOTA_STATE_NAME)


def load_quota_state(path):
    """The state file as {group: {"date": "YYYYMMDD", "at": "HH:MM:SSZ", "channel": name, ...}}; {} when it is absent or
    unreadable - a broken file must never stop a round, it only loses one day's skip."""
    if not path:
        return {}
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError):
        return {}
    groups = data.get("groups") if isinstance(data, dict) else None
    if not isinstance(groups, dict):
        return {}
    return {g: v for g, v in groups.items() if isinstance(g, str) and isinstance(v, dict)}


def quota_time_left(now):
    """R157 И-5 (F7): the time from `now` (an aware datetime) to the next 00:00 UTC as «N h MM min», or «under 1 min» -
    the old «0 h 00 min» read as «no wait left» while the skip still held. One formatter for the plan's reason and the
    refused record's note (orchestrate.record_quota_refusals)."""
    now = now.astimezone(datetime.timezone.utc)
    nxt = (now + datetime.timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
    left = int((nxt - now).total_seconds()) // 60
    return "under 1 min" if left < 1 else "%d h %02d min" % (left // 60, left % 60)


def quota_skips(state, now):
    """{group: reason} for every group refused earlier on the UTC date of `now` (an aware datetime). A date other than
    today's is ignored, so a skip never outlives 00:00 UTC whatever the file holds."""
    now = now.astimezone(datetime.timezone.utc)
    today = now.strftime("%Y%m%d")
    left = quota_time_left(now)
    out = {}
    for g, v in sorted(state.items()):
        if v.get("date") != today:
            continue
        # R157 И-5 (F1): `at` is the start of the run phase the refused call ran in - never after the refusal;
        # R157 И-8 (F4, panel r157i6 A3): of the member `channel` names, and the reason says «a part of a run»
        out[g] = ("quota group «%s» was refused earlier today: %s got provider.quota in a part of a run (the round, "
                  "its retry or its fallback) that began at %s on this machine, and every channel of the group is "
                  "refused until 00:00 UTC (in %s), so it is not started; name it to run it anyway"
                  % (g, v.get("channel") or "a member", v.get("at") or "?", left))
    return out


def apply_quota_skip(plan, reg, skips, named=()):
    """R157 И-2: leave out every enabled channel whose quota group was refused earlier today (`skips` from quota_skips)
    unless the human named it, and switch off an armed run-time fallback that draws on such a group. Called AFTER
    resolve, so the panel, the route, the cascade and the fallbacks have all decided first."""
    if not skips:
        return plan
    for c, p in plan.items():
        g = quota_group(reg, c)
        if p.get("enabled") and g in skips and c not in (named or ()):
            p["enabled"] = False
            p.setdefault("why", []).append(skips[g])
    for c, p in plan.items():
        fbk = p.get("fallback")
        fg = quota_group(reg, fbk["channel"]) if fbk else None
        if p.get("enabled") and fbk and not fbk.get("off") and fg in skips:
            fbk["off"] = "it draws on quota group «%s», refused earlier today until 00:00 UTC" % fg
        nxt = (fbk or {}).get("then")                                   # R181 И-2: the second link, the same rule
        ng = quota_group(reg, nxt["channel"]) if isinstance(nxt, dict) and nxt.get("channel") else None
        if p.get("enabled") and ng in skips and not nxt.get("off"):
            nxt["off"] = "it draws on quota group «%s», refused earlier today until 00:00 UTC" % ng
    return plan


def system_preset_name(system):
    """R180: the --system PRESET NAME a run carries - the file name without its extension, lower-case, however it was
    spelled ('legal-research', 'systems/legal-research.md', an absolute Windows or POSIX path); None for no system."""
    if not system:
        return None
    base = str(system).replace(chr(92), "/").rstrip("/").rsplit("/", 1)[-1]
    name = os.path.splitext(base)[0].strip().lower()
    return name or None


def apply_system_gate(plan, reg, system, named):
    """
    R180 (2026-11-13): a channel with `only_with_system` (a list of --system preset names) is a voice for ONE kind of
    question. The operator 2026-11-09: «Добавить модель https://openrouter.ai/z-ai/glm-5.3-flashx-legal если вопрос
    юридический» - GLM 5.3 FlashX Legal. The harness already marks a legal question: every legal brief runs with
    `--system legal-research` (the source-verification framing, SKILL.md §7.0), so the gate keys on the run's system
    preset name. Off in every other run, with the reason in its plan line; a channel named by its own name runs anyway
    (a name is an instruction - the explicit_only rule); a group word does not start it. Called beside the
    explicit_only gate: after every selection path, before the cascade and the fallbacks.
    """
    chans = reg.get("channels") or {}
    sysid = system_preset_name(system)
    for c, p in plan.items():
        want = (chans.get(c) or {}).get("only_with_system")
        if not want or not p.get("enabled"):
            continue
        want = [str(w).strip().lower() for w in (want if isinstance(want, list) else [want])]
        if sysid in want:
            p["why"].append("only_with_system: this run's --system is %s" % sysid)
        elif c in (named or ()):
            p["why"].append("only_with_system: named in this run, so it runs without --system %s" % " / ".join(want))
        else:
            p["enabled"] = False
            p["why"].append("only_with_system: runs only in a run with --system %s (%s); name %s to run it anyway"
                            % (" / ".join(want), ("this run's system is %s" % sysid) if sysid else "this run has none",
                               c))
    return plan


# R190 (2026-11-17): the kinds that run on the user's own PLAN (a login, no per-token key), plus the OpenCode Go plan.
_SUBSCRIPTION_KINDS = frozenset(("codex", "agy", "grokcli", "musecode", "qwencli", "claudecli", "chatseat", "uiaseat"))


def is_subscription_channel(ch):
    """R190: True for a channel that runs on a subscription - `cost: subscription`, a plan CLI kind, or opencode on the
    Go plan (`opencode-go/...`)."""
    ch = ch or {}
    if ch.get("cost") == "subscription" or ch.get("kind") in _SUBSCRIPTION_KINDS:
        return True
    return ch.get("kind") == "opencode" and str(ch.get("model") or "").startswith("opencode-go/")


def apply_subscription_gate(plan, reg, ready, named):
    """
    R190 (2026-11-17): a channel with `only_with_subscription: true` runs only where a subscription can carry the run.
    The operator, after the R189 tables: «Если подписки нет у меня то, + standard: DeepSeek V4 Pro │ ordeepseekv4pro -
    не запускаем.» - his settings file sets it on ordeepseekv4pro. «A subscription can run» = some channel of the
    registry that runs on a plan (is_subscription_channel), enabled there, is READY on this machine today (`ready`, the
    quota refusals of the day included); with no `ready` callback (a plan without a machine) it is assumed. A channel
    named by its own name runs anyway (a name is an instruction - the explicit_only rule); a group word does not.
    """
    chans = reg.get("channels") or {}
    gated = [c for c, p in plan.items() if p.get("enabled") and (chans.get(c) or {}).get("only_with_subscription")]
    if not gated:
        return plan
    subs = [c for c, ch in chans.items() if isinstance(ch, dict) and ch.get("enabled", True)
            and is_subscription_channel(ch)]
    can = [c for c in subs if ready is None or ready(c) is True]
    for c in gated:
        p = plan[c]
        if can:
            p["why"].append("only_with_subscription: a subscription voice can run here (%s)" % ", ".join(can[:3]))
        elif c in (named or ()):
            p["why"].append("only_with_subscription: named in this run, so it runs although no subscription voice can")
        else:
            p["enabled"] = False
            p["why"].append("only_with_subscription: no subscription voice can run on this machine today (%s); name "
                            "%s to run it anyway" % ("none of %d is ready" % len(subs) if subs else "none is set up", c))
    return plan


def resolve(reg, route=None, only=None, skip=None, sets=None, tier=None, panel=None,
            ready=None, system=None, quota_skips=None):
    # Before anything else: the reserved name points OUTSIDE this registry, so its
    # answer must not depend on what the registry contains (or whether it has panels).
    if panel == PREMIUM_PANEL_NAME:
        raise RouteError(premium_pointer())
    plan = initial_plan(reg)
    # Computed BEFORE anything expands a group, and kept for the explicit_only gate below. The
    # route is re-scanned there rather than passed through, because extract_panel is about to
    # rewrite it and the panel word is not a channel name.
    named_directly = explicitly_named(reg, route=route, only=only, sets=sets)
    named_by_name = set(named_directly)          # R180: the system gate counts names only, never a family word
    ready = _quota_ready(ready, reg, quota_skips, named_by_name)   # R181 И-4: a group refused today is not ready today
    reg["_tier_asked"] = tier
    tier = canon_tier(reg, tier)
    reg["_tier_chosen"] = tier
    reg.pop("_explicit_only_blocked", None)
    # PANEL FIRST, so that a name given afterwards can still put a channel back. «дешевая
    # панель, плюс codex» is a sentence a human will write, and it can only mean what it says
    # if the narrowing happens before the naming; the reverse order would resolve --panel cheap
    # --only codex to an EMPTY round rather than to codex. Note --only stays exclusive - it
    # means "these and nothing else", so `--panel cheap --only codex` runs codex alone. The
    # additive form is the route's ADD mode, not a flag.
    # 🔴🔴 `--panel X` AGAINST A REGISTRY WITH NO PANELS WAS ACCEPTED AND IGNORED. argparse gets
    # its `choices` from the registry file and falls back to None when that file cannot be read,
    # so the flag stayed spellable while `if reg.get("panels")` skipped every filter - a flag
    # accepted, a narrowing not applied, and the round running EVERY channel. That is the
    # decorative-knob defect this repository has now recorded four times, written by the same
    # hand that documented it, in the same round. Two reviewers, independently. Refuse instead.
    if panel and not reg.get("panels"):
        raise RouteError(
            "--panel %r was given but this registry defines no panels at all, so there is "
            "nothing to narrow to. Accepting it silently would run EVERY enabled channel while "
            "looking like a restriction. Add a `panels` object to channels.json, or drop the "
            "flag." % panel)
    if reg.get("panels"):
        route_panel, route = extract_panel(reg, route)
        if route_panel and panel and route_panel != panel:
            raise RouteError(
                "the --panel flag says %r and the route says %r. Neither wins by default - the "
                "same rule as a route and a flag disagreeing about a channel. Pass one of them."
                % (panel, route_panel))
        chosen = panel or route_panel or reg.get("default_panel")
        plan = apply_panel(plan, reg, chosen)
        reg["_panel_chosen"] = chosen
        reg["_panel_from_route"] = bool(route_panel and not panel)
        # 🔴 «запусти на дешевой» IS A COMPLETE INSTRUCTION AND USED TO BE A ROUTE ERROR.
        # After the panel word is consumed the leftover is «запусти на» - filler, no channel -
        # and apply_route's job is to refuse a route that names nothing, so it refused. The
        # refusal was right for its own contract and wrong for the sentence. What distinguishes
        # the two cases is not whether an entity survived but whether an INSTRUCTION did: filler
        # after a panel word means nothing more was asked, while a marker («без …», «только …»)
        # with no entity behind it means a channel name was meant and was misspelled - and
        # swallowing that would silently run a channel the human just excluded. So: markers
        # still raise, filler does not.
        if route_panel and route and not _route_has_entity(reg, route):
            stream = _expand_groups(_scan(route, alias_index(reg)), reg)
            markers = [w for _, k, w in stream if k in ("neg", "subst", "only", "add")]
            if markers:
                raise RouteError(
                    "after the panel word, %r is left and it contains an instruction (%s) with "
                    "no channel behind it. Something was meant here - most likely a misspelt "
                    "channel name - and running the panel while ignoring it would silently "
                    "include or exclude the wrong reviewer."
                    % (route, ", ".join("%r" % m.strip() for m in markers)))
            route = None
    if route:
        plan = apply_route(plan, reg, route)
    plan = apply_flags(plan, reg, only=only, skip=skip, sets=sets)

    # A flag may not silently overturn an exclusion the human stated in prose. Measured
    # 2026-07-31: `--only codex --route "не используй codex"` ran Codex - the EXPENSIVE channel -
    # and printed "route: excluded by name" on the line above "[RUN ] codex". Neither source
    # outranks the other, so a genuine contradiction stops the run and names both sides. This is
    # the same rule as an unparseable route: never guess which one was meant.
    clash = []
    for c, p in plan.items():
        if p.pop("_route_off", False):
            # R142: kept past this check, so a run-time fallback cannot start what the prose
            # excluded (apply_fallback reads it; the marker used to die here).
            p["_user_off"] = "your route text excludes it"
            if p["enabled"]:
                clash.append(c)
    if clash:
        raise RouteError(
            "the route and the flags contradict each other on: %s. The route excluded %s; a "
            "--only/--set flag then re-enabled it. Neither wins by default - decide and pass one "
            "of them, not both. (Reasons recorded: %s)"
            % (", ".join(clash), " and ".join(clash),
               " | ".join("%s: %s" % (c, "; ".join(plan[c]["why"])) for c in clash)))

    # AFTER every selection path has had its say, and before the tier decorates anything: a
    # channel that may only be started by name is either named or it is off. Placed here rather
    # than inside apply_flags/apply_route so that adding a THIRD selection path later cannot
    # reopen the hole - the gate does not care which path enabled the channel.
    named_directly = named_directly | family_absent_from_panel(plan, reg, route=route, only=only,
                                                               named=named_directly, ready=ready)
    plan = apply_explicit_only(plan, reg, named_directly)
    plan = apply_system_gate(plan, reg, system, named_by_name)   # R180: a voice for one kind of question
    was_on = [c for c, p in plan.items() if p["enabled"]]
    plan = _twins_of_excluded(plan, reg, named_directly)      # R153 И-8: before the cascade picks the voices
    if was_on and not any(p["enabled"] for p in plan.values()):
        raise RouteError("everything left to run is a PAID twin of a channel this route replaces (%s). Name the one "
                         "you want, or say what runs instead." % ", ".join(was_on))
    plan = _apply_cascade(plan, reg, ready, named_directly)   # R140 И-3: `ready` from orchestrate.py
    on_before_gate = [c for c, p in plan.items() if p["enabled"]]
    plan = _twin_only_gate(plan, reg, ready, named_directly)  # R168 И-4: a PAID stand-in only where its twin cannot run
    plan = apply_subscription_gate(plan, reg, ready, named_by_name)   # R190: the operator's ordeepseekv4pro
    if on_before_gate and not any(p["enabled"] for p in plan.values()):
        raise RouteError("everything left to run is a PAID copy meant for a machine where its free twin cannot run "
                         "(%s), and that twin can run here. Run the free one, or name the paid one to pay for it."
                         % ", ".join(on_before_gate))
    plan = apply_not_offered_gate(plan, reg, ready)  # R193 И-2: a model its own CLI does not offer here never starts
    plan = apply_fallback(plan, reg, ready)          # R142: after the cascade picked the voices

    # 🔴 DECORATE BEFORE APPLYING THE TIER, not after. The tier now SCALES per-channel values
    # (`reasoning.max_tokens`, `fetch_tool.max_calls`) and OVERRIDES one (`thinking_level`), and
    # all three arrive in the plan through _decorate. Run the other way round - which is how this
    # function read until 2026-08-08 - the tier would have scaled fields that were still None and
    # then had its own values silently overwritten by the registry defaults a line later: a knob
    # that resolves, prints and does nothing, which is the single most repeated defect in this
    # repository. Caught while writing it, by asking what _decorate does rather than assuming.
    plan = _decorate(plan, reg)

    if tier and tier in (reg.get("tiers") or {}):
        t = reg["tiers"][tier]
        # Keyed on KIND, not on the channel name. Named lookups meant a second Gemini channel
        # (3.1 Pro and 3.6 Flash in one round, which is the only way to hear both - the CLI runs
        # one model per call) would silently get no effort and no timeout, i.e. the 3000-second
        # default that took 50 minutes to discover the last time it applied to codex.
        for cname, p in plan.items():
            if p.get("kind") == "agy":
                want = t.get("agy_effort", p.get("effort"))
                if want == "max":
                    # R195 (2026-11-22): the max tier means THIS model's ceiling. agy 1.5.14 brought Gemini 4 Neon and
                    # Hydrogen, whose ladders reach xhigh (measured: --effort xhigh accepted, max -> rc 1), while Argon
                    # and 3.8 Flash stop at high; the one tier value «high» ran the new models a rung under their
                    # ceiling while the note below said «this model's ceiling». The top of the model's own `efforts`
                    # list is the value now; a model without a list keeps the old «high».
                    ladder = [e for e in (((reg["channels"][cname].get("models") or {}).get(p["model"]) or {})
                                          .get("efforts") or []) if e in EFFORT_ORDER]
                    want = max(ladder, key=EFFORT_ORDER.index) if ladder else "high"
                p["effort"] = _clamp_effort(reg, cname, p["model"], want, p)
                p["timeout"] = t.get("agy_timeout", "25m")
                p["_tier_note"] = ("effort %s (this model's ceiling), timeout %s"
                                   % (p["effort"], p["timeout"]))
        # 🔴 CODEX HAD NO TIER TIMEOUT AT ALL, AND NOTHING SAID SO. Only agy's was wired, so
        # `call_codex` fell through to the 3000-second default hard-coded in `_run` - and when a
        # run was killed the harness advised "raise the timeout for that channel", naming a lever
        # that did not exist. `limits` in channels.json was an empty object, and the
        # `timeout_seconds: 2400` that does exist belongs to a DIFFERENT channels.json in the
        # sibling project, which nothing here reads. Two files, one name, and the printed advice
        # pointed at the copy that was not in play.
            elif p.get("kind") == "codex":
                # R114: clamp effort against the model's own ladder. Without this,
                # --set codex=gpt-5.5 with local.json effort=max would send an
                # unsupported value and get a 400 (measured R113: "max is not
                # supported with the gpt-5.5 model"). The clamper reads the model's
                # `efforts` array from channels.json and picks the nearest rung.
                # R190 И-9: «codex 5.6 sol xhigh» - an effort word in the route sets THIS run's effort (clamped too;
                # «ultra» has no rung in the ladders, so it runs max with the clamp's NOTE).
                asked, default = p.pop("_effort_asked", None), p.get("effort")
                p["effort"] = _clamp_effort(reg, cname, p["model"], asked or p.get("effort"), p)
                if asked:
                    p["why"].append("route: effort %s asked for this run - runs %s (the default is %s)"
                                    % (asked, p["effort"], default))
                p["timeout"] = t.get("codex_timeout", "50m")
                # R141: this line said «clamped to this model's ceiling» for EVERY codex run, so
                # gpt-6-astra at xhigh (its ladder tops at max) read as running at its top - the
                # one line that answers «is it at max?» answered yes when it was not.
                # R190 И-11 (2026-12-01): the service tier + the refused-model fallback, in the same line - BEFORE the
                # effort, so the line still ends with the ceiling phrase (suite_r141_codex_sol (f) reads the end).
                p["_tier_note"] = ("timeout %s only - %s - effort %s (%s)"
                                   % (p["timeout"], _codex_tier_and_fallback(reg, cname, p), p.get("effort"),
                                      _ceiling_phrase(reg, cname, p["model"], p.get("effort"))))
            elif p.get("kind") == "opencode":
                p["timeout"] = t.get("opencode_timeout", p.get("timeout") or 120)
                # R158 И-2: the billing path from the model's provider + the registry's cost, not «free» per kind.
                p["_tier_note"] = ("timeout %s only - effort stays %s (--variant flag), opencode CLI: %s"
                                   % (p["timeout"], p.get("effort") or "default",
                                      opencode_billing(p.get("model"),
                                                       ((reg.get("channels") or {}).get(cname) or {}).get("cost"),
                                                       ((reg.get("channels") or {}).get(cname) or {}).get("oc_key"))))
            elif p.get("kind") == "grokcli":
                # R114: clamp effort against the model's own ladder. Without this,
                # --set grokbuild=grok-4.5 with channel effort=xhigh would pass an
                # unsupported value to the CLI (grok-4.5 max is high, no xhigh).
                # The CLI validates locally and exits 1, but clamping here catches
                # it at plan time and prints a NOTE rather than wasting a run.
                p["effort"] = _clamp_effort(reg, cname, p["model"], p.get("effort"), p)
                p["timeout"] = t.get("grokcli_timeout", p.get("timeout") or "40m")
                # R142 И-6 (Grok's audit): «clamped to this model's ceiling» was printed for any
                # effort the ladder accepts - a local `medium` read as the top. Same fix as R141's.
                p["_tier_note"] = ("effort %s (%s), timeout %s"
                                   % (p.get("effort"),
                                      _ceiling_phrase(reg, cname, p["model"], p.get("effort")),
                                      p["timeout"]))
            elif p.get("kind") == "mimocli":
                p["effort"] = _clamp_effort(reg, cname, p["model"], p.get("effort"), p)
                p["timeout"] = p.get("timeout") or "40m"
                p["_tier_note"] = ("effort %s (--variant flag), timeout %s, "
                                   "metered Xiaomi API via mimo CLI"
                                   % (p.get("effort") or "default", p["timeout"]))
            elif p.get("kind") == "musecode":
                # R149 И-2: the channel's own effort, clamped to its model's `efforts`. The ladder
                # stops at xhigh: the SUBSCRIPTION's max thinks no more than xhigh (reasoning
                # 397-428 vs 441-455 tokens, n=2 each, 2026-10-13), though the CLI accepts max.
                p["effort"] = _clamp_effort(reg, cname, p["model"], p.get("effort"), p)
                p["timeout"] = p.get("timeout") or "45m"
                p["_tier_note"] = ("effort %s (%s), timeout %s, Muse Code subscription - the "
                                   "CLI's own login, never a key (META_API_KEY and MODEL_API_KEY "
                                   "are kept out of its environment), approvals off, no writes, no "
                                   "shell, built-in web tools only (no MCP)"
                                   % (p.get("effort"),
                                      _ceiling_phrase(reg, cname, p["model"], p.get("effort")),
                                      p["timeout"]))
            elif p.get("kind") in ("chatseat", "uiaseat"):
                # R200: a chat seat in a panel (geminiseat): its effort is a label the seat's own UI offers, picked and
                # read back by the driver - the tier changes nothing here
                p["_tier_note"] = ("effort %s (the seat's own picker, read back by the driver), timeout %s - the "
                                   "tier changes nothing" % (p.get("effort") or "-", p.get("timeout") or "-"))
            elif p.get("kind") == "qwencli":
                # qwen CLI has NO --effort flag. SUPERSEDED R213-2 (2026-12-27): «the vendor-side defaultEffort
                # governs, advisory here only» - call_qwencli now writes this clamped effort into the per-call
                # system settings (`model.reasoningEffort`), so the value here IS the one on the wire.
                p["effort"] = _clamp_effort(reg, cname, p["model"], p.get("effort"), p)
                p["timeout"] = p.get("timeout") or "25m"
                # R213-2: the plan said «ADVISORY ... vendor-side defaultEffort governs» - true until this release
                # (Qwen Code sent its own default: `high` for the Token Plan's DeepSeek V4 Pro / GLM 5.4), false now.
                p["_tier_note"] = ("effort %s (qwen CLI has no --effort flag; sent as model.reasoningEffort in the "
                                   "run's own system settings file - unless QWEN_CODE_SYSTEM_SETTINGS_PATH or the "
                                   "machine's system settings file is in use: the run log says so), timeout %s (the "
                                   "whole seat: a first run, then on a budget stop one tools-off salvage, both inside "
                                   "it), the provider and plan of the qwen CLI's own settings (e.g. an Alibaba Cloud "
                                   "Token Plan subscription)"
                                   % (p.get("effort") or "Qwen Code's own default", p["timeout"]))
            elif p.get("kind") == "kimicli":
                p["timeout"] = p.get("timeout") or "40m"
                # R142 И-3: nvkimik3 printed «via AIHubMix, no effort control» for a route that is
                # NVIDIA and sends its effort (KIMI_MODEL_THINKING_EFFORT, seen in the session wire).
                _em = ((reg.get("channels") or {}).get(cname) or {}).get("env_model")
                if isinstance(_em, dict):
                    _host = str(_em.get("base_url") or "").split("//")[-1].split("/")[0]
                    p["_tier_note"] = ("timeout %s, effort %s (KIMI_MODEL_THINKING_EFFORT), Kimi "
                                       "Code CLI routed by env to %s, one reviewer (no "
                                       "sub-agents), $0" % (p["timeout"], p.get("effort") or
                                                            _em.get("thinking_effort"), _host))
                else:
                    p["_tier_note"] = ("timeout %s only — no effort control on this free model, "
                                       "Kimi Code CLI via AIHubMix, one reviewer (no "
                                       "sub-agents), $0" % p["timeout"])
        # 🔴 THE TIER DID NOTHING TO THE SPARK CHANNELS, and it looked like it did. The tier
        # varied `thinking.budget_tokens`, but Meta documents that field as "accepted for
        # compatibility but not translated into an effort value" - depth on this endpoint is set
        # by output_config.effort alone, and the code pinned that at xhigh for every tier. So
        # `--tier quick` and `--tier deep` bought the identical review at the identical depth.
        # Probed 2026-08-06 on both Spark models: low/medium/high/xhigh all return 200, `max`
        # returns 400 on both, and so does an invented value - the negative control that proves
        # the endpoint really validates it. xhigh is the true ceiling despite the vendor's own
        # OpenAPI enum listing `max`.
        # 🔴 R149: THAT CEILING WAS SPARK'S, AND THE TIER APPLIED IT TO EVERY MODEL ON THIS KIND.
        # Muse Wonder (`muse-wonder-1.0`) shares the endpoint and documents minimal..max; the tier
        # line overwrote any channel `effort`, so `"effort": "max"` in the registry would have been
        # printed nowhere and sent nowhere. A channel's own effort now wins (clamped to its model's
        # `efforts`); a channel that declares none (the Spark rows) keeps the tier's http_effort.
            elif p.get("kind") == "http":
                p["effort"] = _clamp_effort(reg, cname, p["model"],
                                            p.get("effort") or t.get("http_effort", "xhigh"), p)
                p["_tier_note"] = ("effort %s (%s), thinking budget %s, output floor %s"
                                   % (p["effort"],
                                      _ceiling_phrase(reg, cname, p["model"], p["effort"]),
                                      t.get("http_thinking_budget"), t.get("http_floor")))
        # 🔴 THE TIER USED TO REACH 4 OF 11 RUNNING CHANNELS AND READ LIKE A GLOBAL CONTROL.
        # Igor, 2026-08-08: «не понятно визуально, чем отличается strategic от Deep» - and the
        # true answer was "a timeout", because these three families were never wired at all.
        # They are now, as MULTIPLIERS on each channel's own registry values rather than as
        # absolute numbers, so `strategic` (scale 1) is bit-for-bit what ran before and only
        # `deep` costs anything new. An absolute value here would have quietly DOWNGRADED
        # qwen38max, whose registry effort is already xhigh.
        # 🔴 THE TIER STOPPED TOUCHING THESE CHANNELS IN R43, AND THE NOTE HAD TO CHANGE WITH IT.
        # It used to multiply `reasoning.max_tokens` and `fetch_tool.max_calls` by the tier's two
        # scales; with one tier a multiplier is an obfuscated constant, so both are gone and the
        # depth is declared in each channel's own block at that vendor's ceiling. What the note
        # prints now is therefore the RESOLVED DEPTH rather than a delta - because with nothing to
        # compare against, "nothing this tier can raise on this channel" is technically true, says
        # nothing a reader can act on, and reads like a limitation rather than like a ceiling.
            elif p.get("kind") in ("openrouter", "oai"):
                r = p.get("reasoning") if isinstance(p.get("reasoning"), dict) else {}
                if r.get("effort"):
                    depth = "reasoning effort %s (this model's declared ceiling)" % r["effort"]
                elif r.get("max_tokens"):
                    depth = "reasoning budget %s tokens" % r["max_tokens"]
                else:
                    depth = "no reasoning knob on this model"
                room = ("; %s tokens for reasoning+answer together" % p["max_tokens"]
                        ) if p.get("max_tokens") else ""
                p["_tier_note"] = depth + room
            elif p.get("kind") == "gemini":
                # Believed impossible until 2026-08-08: the 08-07 probe sent `thinking_level` at
                # the top level, got "Unknown parameter", and concluded the knob did not exist.
                # It lives in `generation_config`. See the goog36flash block in channels.json.
                #
                # 🔴 THE NOTE USED TO PRINT THE VALUE AND CALL THAT A DIFFERENCE. With Igor's
                # 08-08 change both tiers sit at `high`, so "tier: thinking_level=high" would have
                # appeared under `deep` looking exactly like a raise, on a channel where the tier
                # now changes nothing. Same defect as the xai line the panel caught a day earlier:
                # a note that reports what was SENT rather than what was CHANGED. The ceiling is
                # read from the channel's own `thinking_levels`, so the sentence cannot go stale
                # if the vendor adds a level.
                before = p.get("thinking_level")
                lvl = t.get("gemini_thinking_level")
                if lvl:
                    p["thinking_level"] = lvl
                    ladder = p.get("thinking_levels") or []
                    if before and before != lvl:
                        p["_tier_note"] = "thinking_level %s -> %s" % (before, lvl)
                    elif ladder and lvl == ladder[-1]:
                        p["_tier_note"] = ("thinking_level %s, the top of %s - this channel's "
                                           "ceiling" % (lvl, "|".join(ladder)))
                    else:
                        p["_tier_note"] = "thinking_level=%s" % lvl
            elif p.get("kind") == "xai":
                # 🔴 "no depth knob on this VENDOR" was the first wording and it was wrong in a
                # way that mattered: xAI's own docs document `reasoning_effort` on grok-4.5 and
                # `reasoning.effort` on grok-4.20-multi-agent. It is THIS MODEL that refuses it -
                # `400 Model grok-4.20-0309-reasoning does not support parameter reasoningEffort`,
                # returned identically for the top-level and the nested placement on
                # /v1/responses, while an invented sibling key returns 200 and is ignored. So the
                # refusal is model-level, not a placement mistake (which is what it WAS for
                # Gemini). Probed 2026-08-08 after qwen38max objected, correctly, that a single
                # 400 from one placement is the exact error this round had just fixed elsewhere.
                # It also gets the tier's TIMEOUT now; before 2026-08-08 the dispatcher passed
                # none, so `deep` was a literal no-op here while this line said "wall-clock".
                p["timeout"] = t.get("codex_timeout", "50m")
                p["_tier_note"] = ("no depth knob on THIS MODEL (other xAI models have one); "
                                   "%s tokens for reasoning+answer together, timeout %s"
                                   % (p.get("max_tokens"), p["timeout"]))
    return plan


def _decorate(plan, reg):
    """
    Attach everything the dispatcher and the printout need but must not look up by name.

    `model_label` exists because `gemini-3.6-flash` is a slug, not a name a human tracks across
    a five-channel plan; Igor asked for the readable form. It is resolved AFTER routing, because
    the model can still change during routing and a label captured earlier would describe the
    model that was NOT run - a caption disagreeing with its picture, which is the failure mode
    this project keeps measuring in prose.
    """
    for cname, p in plan.items():
        ch = reg["channels"].get(cname, {})
        m = (ch.get("models") or {}).get(p.get("model")) or {}
        # The slot travels alone into the dispatcher and into _system_for; anything that has to
        # answer "which channel is this" without a surrounding dict has to be IN it.
        p["_name"] = cname
        p["model_label"] = m.get("label") or p.get("model")
        p["data_policy"] = m.get("data_policy")
        # 🔴 R90 iter 2 (2026-09-14): when apply_flags accepted an unlisted slug as a HYPOTHESIS
        # for a network-API kind (see ALLOW_ARBITRARY_MODEL_KINDS), `m` is `{}` above, so the label
        # falls back to the raw slug and data_policy is None. That silently reads as "no policy",
        # which is a claim; the honest read is "unknown". Say so in the strings the plan actually
        # prints, so `--dry-run` shows this state clearly before the paid call.
        if p.get("model_hypothesis"):
            if not m.get("label"):
                p["model_label"] = "%s [HYPOTHESIS]" % p.get("model")
            if not m.get("data_policy"):
                p["data_policy"] = "UNKNOWN (vendor default terms apply)"
        # 🔴 THE NAME IS NOT THE GUARANTEE. Igor asked for `Spark12Cont` so that running a
        # non-Contributor model would be visible - but a label is a string that asserts a mutable
        # value, which is the exact rot this project keeps measuring elsewhere. The label would
        # go on saying "Cont" after `--set spark12cont=muse-spark-1.2`. So the label is backed by
        # two mechanisms that cannot be ignored: each channel lists only the models it may run
        # (checked at load), and any departure from the registry default is flagged HERE and
        # printed in the plan before a penny is spent.
        p["model_default"] = ch.get("model")
        if ch.get("model") and p.get("model") != ch.get("model"):
            p["model_overridden"] = True
            p["why"].append("⚠ MODEL OVERRIDDEN: this channel is named for %s but is set to run "
                            "%s" % (ch["model"], p.get("model")))
        web = ch.get("web") or {}
        p["web"] = {k: v for k, v in web.items() if not k.startswith("_")} if web else None
        # Wire-level knobs that belong to the channel rather than to the tier. Passed through so
        # the dispatcher never has to re-open the registry, and so --dry-run shows them.
        # 🔴 `tools` WAS MISSING FROM THIS LIST AND NOBODY COULD HAVE NOTICED. goog36flash declares
        # tools:["google_search","url_context"] and the dispatcher reads p.get("tools") - which was
        # always None, so call_gemini_direct fell through to its own hard-coded default. The
        # default happened to be the identical pair, so the registry entry produced the right
        # behaviour while being decorative: the exact shape of `channels.spark.model`, and the
        # exact reason that one survived for weeks. It would have become a real defect the first
        # time anyone edited the registry to drop url_context. Both homes still exist (the literal
        # is a deliberate fallback for a corrupt registry) but the registry now actually wins.
        # 🔴 fallback_model (SINGULAR, the Spark HTTP Contributor→Standard retry) was missing
        # from this tuple from the day R62 shipped the feature: the dispatcher reads
        # p.get("fallback_model"), the plan never carried it, so the registry's one documented
        # auto-fallback could never fire - decorative config in its purest form, found by
        # grokbuild in R73 (the R62 test called call_http_reviewer directly and so tested the
        # function, not the wiring). `read_order`/`reading_note`/`must_read` are deliberately
        # NOT here: those are reader-side fields stamped from the registry at the handoff site
        # (one home) - copying them into the plan too would be a second home that drifts.
        # 🔴 supported_efforts (R75): the THIRD field found dead at this allow-list in three
        # consecutive rounds - read_order (R73), fallback_model (R74), now the R43 effort
        # ladder, which echocheck reads from the PLAN slot. Without the copy its per-channel
        # arms silently degraded to the ["low","medium","high"] literal R43 existed to kill.
        # Caught by the R75 suite's derived-candidate test, not by a review.
        # 🔴 max_turns (R85, 2026-09-11): the Claude Code CLI turn ceiling. Added HERE in the
        # same commit as the dispatcher's p.get("max_turns") - the fourth field in this list's
        # history, and the first added before it could be found dead.
        for extra in ("reasoning", "max_tokens", "toolsets", "role", "fetch_tool", "tools",
                      "provider", "provider_route", "prompt_suffix", "distribution",
                      "thinking_level", "thinking_levels", "fallback_models",
                      "fallback_model", "supported_efforts", "max_turns", "max_tool_calls",
                      "price_per_m", "served_as"):
            # R190: price_per_m (a relay's list price) feeds call_oai_reviewer's spend ESTIMATE - added with the
            # dispatcher's p.get("price_per_m") in the same commit (this list's dead-field history above).
            # 🔴 max_tool_calls (R144 И-4): qwen38maxcli declared 50 since R128-F and nothing read
            # it - call_qwencli hard-coded the same 50. The fifth field found dead at this list.
            if ch.get(extra) is not None:
                p[extra] = ch[extra]
        # Hints are stored ONCE at top level and referenced, because the same 1.5 KB paragraph
        # belongs to both agy channels and a copy in each is a copy that drifts. Resolved here so
        # the dispatcher never re-opens the registry, and so --dry-run can show it.
        hint = ch.get("fetch_fallback_hint")
        ref = ch.get("fetch_fallback_hint_ref")
        if ref and not hint:
            hint = (reg.get("hints") or {}).get(ref)
            if hint is None:
                p["why"].append("⚠ fetch_fallback_hint_ref %r is not in `hints` - no hint sent"
                                % ref)
        if hint:
            p["fetch_fallback_hint"] = hint
    return plan


# Ordered weakest to strongest, so clamping can pick the nearest available rung.
# R114: added xhigh and max so that _clamp_effort can position them correctly
# when a model's ladder does not include them (e.g. grok-4.5 has no xhigh,
# gpt-5.5 has no max). Without these entries, unlisted values fell through to
# index len-1 by accident; with them, the ordering is explicit and ties break
# upward as documented. "none" is below low for codex models that list it.
EFFORT_ORDER = ["none", "low", "medium", "high", "xhigh", "max"]


def _ceiling_phrase(reg, cname, model, effort):
    """Say whether `effort` IS this model's top rung, from the model's own `efforts` list."""
    avail = ((reg["channels"][cname].get("models") or {}).get(model) or {}).get("efforts") or []
    ranked = [e for e in avail if e in EFFORT_ORDER]
    if not ranked:
        return "no effort ladder listed for this model"
    top = max(ranked, key=EFFORT_ORDER.index)
    return "this model's ceiling" if effort == top else "this model's ceiling is %s" % top


def served_alternatives(reg, cname, model):
    """R190 И-11 (2026-12-01): the listed models a fallback may pick instead of `model`, in registry order - every one
    but `model` and those the registry marks `retired`. Until R190 И-11 the route's refused-model step took the FIRST
    listed model, which for codex was gpt-5.5: retired from Codex 2026-10-14, and on a ChatGPT sign-in Codex answers
    «The 'gpt-5.5' model is not supported when using Codex with a ChatGPT account» (measured 2026-12-01,
    runs/r190-asale-wokey-models/i11/live_gpt55.out)."""
    models = reg["channels"][cname].get("models") or {}
    return [m for m, v in models.items() if m != model and not (v or {}).get("retired")]


def codex_refusal_fallback(reg, cname, model, effort):
    """R190 И-11: what a codex call runs when Codex refuses `model` at the start (orchestrate.call_codex keys on the
    measured refusal): the channel's default model when that is another model the registry does not mark retired, else
    the first served alternative; the effort clamped to that model's ladder. [model, effort], or None."""
    alts = served_alternatives(reg, cname, model)
    if not alts:
        return None
    dflt = reg["channels"][cname].get("model")
    pick = dflt if dflt in alts else alts[0]
    return [pick, _clamp_effort(reg, cname, pick, effort or reg["channels"][cname].get("effort"), {"why": []})]


def _codex_tier_and_fallback(reg, cname, p):
    """R190 И-11 (2026-12-01): the codex plan's service tier, a retired model's NOTE and the refused-model fallback -
    each said in the plan, never silent. Returns the text for the channel's plan line.
    - service tier: the registry's `service_tier` goes to the CLI as -c service_tier="<value>" (call_codex); the
      reasons and the measurement are the registry's `_service_tier` note. None = the CLI's own setting, which on the
      operator's machine asked for Fast (2x the included usage) on 2026-12-01.
    - retired: a model the registry marks retired is planned as named (an API-key login may still serve it), with a
      NOTE; Codex on a ChatGPT sign-in refuses it at the start and call_codex then runs the fallback.
    - fallback: codex_refusal_fallback, stored in the plan as `refusal_fallback` for the dispatcher."""
    ch = reg["channels"][cname]
    mv = (ch.get("models") or {}).get(p.get("model")) or {}
    if mv.get("retired"):
        p["why"].append("NOTE: %s was retired from Codex on %s - on a ChatGPT sign-in Codex refuses it at the start "
                        "(gpt-5.5 measured 2026-12-01), and this voice then runs the fallback named in its line"
                        % (p.get("model"), mv.get("retired")))
    tier = ch.get("service_tier")
    p["service_tier"] = tier
    fb = codex_refusal_fallback(reg, cname, p.get("model"), p.get("effort"))
    p["refusal_fallback"] = fb
    if not tier:
        txt = "service tier: the CLI's own setting (none set here - it may be Fast, 2x the included usage)"
    elif tier == "default":
        txt = 'service tier Standard (-c service_tier="default": not Fast, whatever the CLI\'s own setting or the model\'s catalog default)'
    else:
        txt = 'service tier %s (-c service_tier="%s") - Fast counts 2x the included usage' % (tier.upper(), tier)
    if fb:
        txt += "; if Codex refuses %s at the start: %s at %s" % (p.get("model"), fb[0], fb[1])
    return txt


def _clamp_effort(reg, cname, model, want, slot):
    """
    Not every model exposes every effort. `gemini-3.1-pro` has only low and high; asking it for
    medium is not ignored, it is a hard launch failure (exit 1, empty result, 3 seconds). The
    'standard' tier maps to medium, so an unclamped tier would silently kill every standard-tier
    agy run. Clamp to the nearest available rung and say so in the plan.

    Reads the efforts of the CHANNEL BEING CLAMPED. It used to read `reg["channels"]["agy"]`
    unconditionally, so a second Gemini channel would have been clamped against the first one's
    model table - the right answer for the wrong channel, which is invisible whenever the two
    happen to agree and wrong exactly when they do not.
    """
    avail = ((reg["channels"][cname].get("models") or {}).get(model) or {}).get("efforts")
    if not avail or want in avail:
        return want
    want_i = EFFORT_ORDER.index(want) if want in EFFORT_ORDER else len(EFFORT_ORDER) - 1
    # Ties break UPWARD. This channel exists to produce a second opinion; an under-thought
    # review is confidently wrong, and that costs a bad decision, which is dearer than the extra
    # quota. The NOTE keeps the upgrade visible rather than silent.
    best = min(avail, key=lambda e: (abs(EFFORT_ORDER.index(e) - want_i),
                                     -EFFORT_ORDER.index(e)) if e in EFFORT_ORDER else (99, 0))
    slot["why"].append("NOTE: %s has no '%s' effort (available: %s) - clamped to '%s'"
                       % (model, want, ", ".join(avail), best))
    return best


# 🔴 "IS THE INTERNET ON FOR ALL OF THEM?" HAD TO BE ANSWERED BY A HUMAN READING SOURCE CODE.
# Igor asked it on 2026-08-08 and the honest reason he had to ask is that the plan printed a web
# line for exactly one FAMILY - the channels carrying a `web` object, i.e. openrouter and oai.
# grok420 (server-side agent tools), goog36flash (google_search + url_context), codex
# (-c tools.web_search=true) and both Spark channels (the web_search tool block) all had live
# web access and printed NOTHING about it, so the plan read as "these four are offline".
# A capability that is on but invisible gets asked about, doubted, and eventually re-implemented.
# Keyed on `kind`, like the dispatcher, so a new channel of a known kind inherits the line.
def _web_line(p):
    """One line describing this channel's live-web access, for every kind. None = no access."""
    kind = p.get("kind")
    if kind in ("openrouter", "oai"):
        w = p.get("web") or {}
        if not w.get("enabled"):
            base = None
        elif p.get("provider") == "mimo":
            base = ("web: the VENDOR's own search tool - it opens whole pages itself, so its "
                    "citations are page-level rather than search excerpts")
        else:
            base = ("web: OpenRouter search plugin via %s, max %s results - billed PER SEARCH"
                    % (w.get("engine", "provider default"), w.get("max_results", "default")))
        ft = p.get("fetch_tool") or {}
        if ft.get("enabled"):
            add = ("harness page-fetch tool, up to %s pages (WE run these, so they are the only "
                   "grounding this channel can prove)" % (ft.get("max_calls") or 8))
            base = base + " + " + add if base else "web: " + add
        if p.get("agent_harness") == "opencode":         # R190 И-4: a relay voice that runs as an opencode agent
            base = ("web: as an AGENT in opencode where opencode 2.2.6+ runs (the run's [transport] line says which) "
                    "- opencode's own web fetch + your opencode MCP servers; in our own loop - %s"
                    % (base[5:] if base else "none"))
        elif p.get("agent_harness") == "kimi":           # R194 И-2: the same relay voice as a Kimi Code CLI agent
            base = ("web: as an AGENT in Kimi Code CLI where it runs (the run's [transport] line says which) - its "
                    "own web tools + your Kimi Code MCP servers (firecrawl's paid tools denied); else the opencode "
                    "agent or our own loop - %s" % (base[5:] if base else "none"))
        return base
    if kind == "gemini":
        return ("web: Google's own retrieval - %s. url_context reaches pages a plain fetch is "
                "refused; google_search citations are redirect wrappers naming the publisher "
                "domain, resolved to real URLs by the citation audit"
                % ", ".join(p.get("tools") or ["google_search", "url_context"]))
    if kind == "xai":
        # R182 И-2: the bound on the vendor's loop is printed with the plan, before anything is spent.
        turns = ("at most %d turns (max_turns)" % int(p["max_turns"]) if p.get("max_turns")
                 else "as many turns as the server's own unpublished cap allows")
        return ("web: xAI Agent Tools (%s) on /v1/responses - the vendor runs the loop and OPENS "
                "pages itself, %s; chat/completions has had no search since live_search went 410"
                % (", ".join(p.get("tools") or ["web_search"]), turns))
    if kind == "http":
        return ("web: the vendor's web_search tool is granted on every call - but a grant is "
                "PERMISSION, not instruction; the search count in the run log is the only proof "
                "it was used")
    if kind == "codex":
        return "web: built-in search via `-c tools.web_search=true`, plus its MCP page readers"
    if kind == "agy":
        return "web: the CLI's own agent tools plus its MCP servers (search, fetch, browser)"
    if kind == "grokcli":
        return ("web: the CLI's built-in web_search and web_fetch, ON by default - the flag is "
                "--disable-web-search, so access here is opt-OUT, not opt-in. The vendor runs the "
                "loop and opens the pages, so this channel's grounding is its own claim and the "
                "harness fetches nothing to check it against")
    if kind == "opencode":
        # R158 И-2: «the free model runs through opencode's infrastructure» was printed for a wokey channel too.
        return ("web: opencode CLI's built-in agent tools - the model runs through %s, which may "
                "include search. The harness does not control which tools the agent uses; "
                "grounding is the agent's own claim" % _opencode_where(p.get("model")))
    if kind == "claudecli" and p.get("bypass_permissions") is False:
        # R204 I-2: the kit ships bypass off - dontAsk with only the review tools pre-approved.
        return ("web: Claude Code CLI's WebSearch / WebFetch and read-only file tools (Read, Grep, Glob), "
                "pre-approved; the shell and write tools removed, every other tool and MCP server denied "
                "without a prompt (`--permission-mode dontAsk`). Grounding is the agent's own claim")
    if kind == "claudecli":
        return ("web: Claude Code CLI's built-in tools and every MCP server in YOUR Claude Code "
                "config, ALL WITHOUT PERMISSION PROMPTS (`--permission-mode bypassPermissions`, "
                "on purpose): the reviewer can run shell commands and edit files on this "
                "machine; your deny rules and hooks still apply. Grounding is the agent's own "
                "claim")
    if kind == "mimocli":
        return ("web: mimo CLI's built-in agent tools (fork of opencode) - the model runs "
                "through Xiaomi's API which may include search. The harness does not control "
                "which tools the agent uses; grounding is the agent's own claim")
    if kind == "qwencli" and p.get("bypass_permissions") is False:
        # R204 I-2: the kit ships bypass off - plan mode, only the two web tools pre-approved.
        return ("web: Qwen Code CLI's web_fetch and web_search, pre-approved, in plan mode (`--approval-mode "
                "plan`: no shell, no file edits). Grounding is the agent's own claim")
    if kind == "qwencli":
        return ("web: Qwen Code CLI's built-in web_fetch and web_search PLUS every MCP server "
                "in ~/.qwen/settings.json (scrapling, crawl4ai, cloakbrowser, playwright, jina, "
                "firecrawl with 14 metered tools excluded, github, exa, tavily), ALL WITHOUT "
                "PERMISSION PROMPTS (`--yolo`, on purpose): the reviewer can run shell commands "
                "and edit files on this machine; your deny-lists and hooks still apply. "
                "Grounding is the agent's own claim")
    if kind == "musecode":
        return ("web: Muse Code CLI's built-in web_search and web_fetch ONLY (-c run.toolset): the "
                "MCP servers in YOUR Muse Code settings still start but the model cannot call them. "
                "Approvals off (a headless run cannot answer one, and the first web fetch asks), no "
                "writes, no shell. The vendor runs the loop; grounding is the agent's own claim")
    if kind == "kimicli":
        return ("web: Kimi Code CLI's built-in tools (Claude Code fork) - non-interactive "
                "`-p` mode, no tool approvals. The model may use search and page-reading "
                "tools configured in ~/.kimi-code/config.toml. Grounding is the agent's "
                "own claim")
    if kind == "chatseat":
        # R173 И-2 (2026-11-02): the CDP transport (claudeaiseat / cgptseat). The vendor's own
        # web UI drives the search. On chatgpt.com the pill «Поиск в сети» selects it (R147 И-3);
        # claude.ai searches on its own with no visible switch and reports its sources.
        return ("web: the chat vendor's native search runs inside its own web UI (claude.ai or "
                "chatgpt.com) under this chat seat's dedicated Chrome profile. The harness neither "
                "picks the engine nor opens the pages; grounding is the vendor's own list of "
                "sources and the chat seat records what came back")
    if kind == "uiaseat":
        # R173 И-2: the native-app UIA transport (cldesktopseat / cgptdeskseat). Same vendor
        # account as the chat seat; search works through the desktop app's own UI (R161 И-2).
        return ("web: the native desktop app (Claude Desktop MSIX or the daily OpenAI.Codex app) "
                "drives search under this seat's vendor account; the UIA driver presses the "
                "picker and reads the DOM/UIA tree, never a browser - so grounding is the "
                "vendor's own list of sources as the app reports them")
    return None


# R158 И-2: the fields an ADDED channel's plan block prints by VALUE, in full - where a document goes, or where it goes
# next (`fallback`); every other field the channel sets is printed by NAME, so nothing it sets is hidden.
_ADDED_DEST_FIELDS = ("kind", "model", "provider", "provider_route", "base_url", "endpoint", "env_model", "fallback")
_ADDED_SHOWN = frozenset(_ADDED_DEST_FIELDS) | {"cost", "enabled", "explicit_only", "aliases", "data_policy",
                                                "prompt_suffix"}


def _added_channel_lines(cname, ch, applied):
    """The compact plan block of a channel the user's settings file ADDS (R158 И-2): 2-4 lines instead of one per
    field. Panel r158i1 (6 of 6 voices): show the destination, the billing class, how it starts and what is added to
    every brief, and keep every other field it sets visible by name."""
    dest = ", ".join("%s %s" % (f, ch[f]) for f in _ADDED_DEST_FIELDS if ch.get(f) not in (None, "", [], {}))
    cost = ch.get("cost")
    if ch.get("kind") == "opencode":
        bill = opencode_billing(ch.get("model"), cost, ch.get("oc_key"))
    elif cost:
        bill = "cost %s%s" % (cost, "" if cost in _NON_PAID_COSTS else " - PAID per call")
    else:
        bill = "billing UNKNOWN (no cost)"
    names = [cname] + [a for a in (ch.get("aliases") or []) if a != cname]
    for mdef in (ch.get("models") or {}).values():
        if isinstance(mdef, dict):
            names += [a for a in (mdef.get("aliases") or []) if a not in names]
    if ch.get("enabled") is False:
        start = "OFF - starts only when named (%s)" % ", ".join(names)
    elif ch.get("explicit_only"):
        start = "ON, explicit_only - runs only when named (%s)" % ", ".join(names)
    else:
        start = "ON - runs in its panel (%s), and by name (%s)" % (ch.get("panel"), ", ".join(names))
    ps = ch.get("prompt_suffix")
    ps_text = (ps.get("text") if isinstance(ps, dict) and ps.get("enabled", True)
               else ps if isinstance(ps, str) else None)
    out = ["               %s; %s" % (dest or "no destination field", bill),
           "               %s; prompt_suffix: %s" % (start, "YES - %d chars added to every brief" % len(ps_text)
                                                      if ps_text else "none")]
    dp = str(ch.get("data_policy") or "").strip()
    if dp:
        first = dp.split(". ", 1)[0].rstrip(".") + "."
        out.append("               data: %s" % (first if len(first) <= 200 else first[:197] + "..."))
    rest = sorted({f for c, f, _b, _a in applied if c == cname} - _ADDED_SHOWN)
    if rest:
        out.append("               also sets: %s (values in your settings file)" % ", ".join(rest))
    return out


def _short(value, cap=90):
    """A value a human can take in at a glance. The full object is in the file they are reading."""
    text = repr(value)
    return text if len(text) <= cap else text[:cap - 3] + "..."


def format_plan(plan, reg):
    lines = ["RESOLVED PLAN", "-" * 78]
    # Printed BEFORE the channels, every run, whether or not it changed anything. A settings file
    # that is only mentioned when it acts is a file people forget they wrote; this project has
    # measured the same shape twice already (a `--set` that moved a tier, a `data_policy` nobody
    # re-read). The plan is the one screen a human is guaranteed to look at before spending.
    ov = reg.get("_overlay") or {}
    if ov.get("present"):
        via = ("  (path chosen by %s - a project's .claude/settings.json can set that variable, "
               "so transport fields are refused here)" % OVERLAY_ENV
               ) if ov.get("trust") == OVERLAY_TRUST_REDIRECTED else ""
        lines.append("  local settings: %s%s" % (ov["path"], via))
        sharp = {(c, f) for c, f, _b, _a in ov.get("sharp", [])}
        # R158 И-2: an ADDED channel prints one compact block instead of a line per field - 13 wokey channels took
        # the cheap plan from 115 to 342 lines on every run, the 🔴 lines drowned in their own `None -> value` rows.
        # The block still says where a document goes, how the channel starts and what is added to every brief,
        # and NAMES every other field it sets; the acceptance gate still covers every field (ov["sharp"]).
        added_ch = {c for c in ov.get("added", []) if not str(c).startswith("tier:")}
        for cname in ov.get("added", []):
            lines.append("           - 🔴 %s is a channel YOUR settings file adds; it is not part "
                         "of this release" % cname)
            if cname in added_ch:
                lines.extend(_added_channel_lines(cname, (reg.get("channels") or {}).get(cname) or {},
                                                  ov.get("applied", [])))
        for cname, field, before, after in ov.get("applied", []):
            if cname in added_ch:
                continue
            # 🔴 The sharp ones are marked in the SAME list rather than split into a second block.
            # A separate "dangerous changes" section is read as a section about someone else: what
            # has to be legible is that this line, among the ordinary ones, moves a document.
            mark = "🔴 " if (cname, field) in sharp else ""
            # 🔴 TRUNCATED, because the first version printed a whole `models` block - the shipped
            # one carries several hundred characters of prose - and the warning under it scrolled
            # off. A warning nobody can read is this project's own definition of a dead gate, and
            # it had just been rebuilt into the line meant to prevent a silent redirect.
            lines.append("           - %s%s.%s: %s -> %s (yours, not the shipped default)"
                         % (mark, cname, field, _short(before), _short(after)))
        for old, new in ov.get("renamed", []):
            lines.append("           - %r in your file resolved to the channel now called %r"
                         % (old, new))
        if not ov.get("applied") and not ov.get("renamed"):
            lines.append("           - present but changes nothing")
        if sharp:
            lines.append("           🔴 marked lines change WHERE a document goes or WHAT is added "
                         "to it.")
            if not ov.get("sharp_acked"):
                lines.append("           🔴🔴 NOT YET ACCEPTED. This file survives every update, so "
                             "one write to it")
                lines.append("              would otherwise re-point a channel forever, silently. "
                             "If you made these")
                lines.append("              changes, run once:   python \"%s\" --accept-settings"
                             % os.path.join(HERE, "routing.py"))
                lines.append("              If you did NOT, look at %s before anything else."
                             % ov["path"])
        lines.append("-" * 78)
    # The other config file. Until 1.8.0 this was checked only by `doctor.py`, so the strict file
    # printed itself every run and the file that can repoint a vendor printed nothing - which is
    # how a safety rule ends up steering people towards the quiet path.
    drift = reg.get("_drift")
    if drift and drift.get("changed"):
        lines.append("  🔴 channels.json has been edited since it was installed - %d field(s):"
                     % len(drift["changed"]))
        for cname, field, before, after in drift["changed"][:12]:
            lines.append("           - %s.%s: %r -> %r" % (cname, field, before, after))
        if len(drift["changed"]) > 12:
            lines.append("           - ... and %d more" % (len(drift["changed"]) - 12))
        lines.append("           That file is inside the folder an update replaces. Move it with:"
                     "  python upgrade.py --migrate")
        lines.append("-" * 78)
    # WHICH REVIEWERS ARE IN THE ROOM, printed above the list of them. Separate from `--tier`,
    # which is how deep each one goes: two axes, two lines, because collapsing them into one
    # word is what made `strategic` and `deep` indistinguishable until 2026-08-08.
    chosen = reg.get("_panel_chosen")
    panels = reg.get("panels") or {}
    if chosen and panels:
        admits = set(panels[chosen]["includes"])
        others = sorted(set(panels) - {chosen})
        how = (" (named in your route text)" if reg.get("_panel_from_route")
               else " (the default)" if chosen == reg.get("default_panel")
               else " (from --panel)")
        lines.append("  panel: %s%s - who is in the room. (--tier is how deep each of them goes.)"
                     % (chosen, how))
        for other in others:
            # What the OTHER panel would do, by name, every run. A cheaper option mentioned only
            # when someone already knows to ask for it is an option nobody takes; and the
            # reverse - what `cheap` gives up - has to be equally visible, because a panel that
            # silently reviews LESS is as much a defect as one that silently spends more.
            oadmits = set(panels[other]["includes"])
            # R154 И-8 (F11): an `explicit_only` channel starts by its own name only, so switching the
            # panel neither adds nor drops it - the line listed agy31pro / mcwonder10cont / orwonder /
            # wonder10 as «would ALSO run» while a standard run started none of them.
            gain = sorted(c2 for c2, p2 in plan.items()
                          if reg["channels"][c2].get("panel") in oadmits - admits
                          and p2.get("default_enabled") and not p2.get("explicit_only"))
            lose = sorted(c2 for c2, p2 in plan.items()
                          if reg["channels"][c2].get("panel") in admits - oadmits
                          and p2.get("default_enabled") and not p2.get("explicit_only"))
            if gain:
                lines.append("           - --panel %s would ALSO run: %s"
                             % (other, ", ".join(gain)))
            if lose:
                lines.append("           - --panel %s would DROP: %s" % (other, ", ".join(lose)))
        for cname in reg.get("_panel_defaulted") or []:
            lines.append("           - 🔴 %s declares no panel; defaulted to %r. Shipped channels "
                         "always declare one, so this is a channel your settings file added."
                         % (cname, reg.get("default_panel")))
        lines.append("-" * 78)
    # 🔴 THE TIER LINE PRINTS THE WORD THAT WAS TYPED AND THE TIER THAT RESOLVED, even when they
    # are the same. A collapse from two names to one is exactly the moment when a human keeps
    # typing the old word for months; saying nothing would let `--tier deep` look like it still
    # selects something. The second sentence is what stops the first from being a boast.
    if reg.get("_tier_chosen"):
        asked, got = reg.get("_tier_asked"), reg["_tier_chosen"]
        extra = ("" if str(asked).lower() == got.lower() else
                 " (you asked for %r; it is an alias)" % asked)
        lines.append("  tier: %s%s - how deep each reviewer goes. There is exactly ONE tier since "
                     "2026-08-15" % (got, extra))
        lines.append("           and it is every channel's own ceiling, so this is not a choice "
                     "and cannot be lowered.")
        lines.append("           A panel changes WHO is in the room; it never changes this.")
        lines.append("-" * 78)
    # Channels that a word ALMOST reached. Printed by name, because the whole point of the change
    # is that «--only openrouter» now means one channel fewer than it did, and a set that silently
    # shrinks is indistinguishable from a set that did not.
    blocked = reg.get("_explicit_only_blocked") or []
    if blocked:
        # 🔴 R155 И-3: a model reachable over several transports gets ONE line, and it must not say «never through a
        # group» - its own word (`one_voice_groups`) does start it. Three «wonder10 ... never through a group» lines
        # on every standard run told the reader the opposite of the rule.
        shown = set()
        for gname, members in sorted(one_voice_groups(reg).items()):
            hit = [c for c in members if c in blocked]
            if not hit:
                continue
            shown.update(hit)
            # 🔴 R185 (2026-11-16): orgrok420 became explicit_only while grok420 - the same model, xAI direct - stays
            # in the operator's panel. Where another member of the model's group STARTED in this run the voice is
            # there and «was NOT started» would be false; the held-back copy says why in its own [skip] line.
            if any((plan.get(c) or {}).get("enabled") for c in members if c not in hit):
                continue
            al = [str(a) for a in ((reg.get("groups") or {}).get(gname) or {}).get("aliases") or []]
            # R185: the first alias and the first spaced alias can be the same phrase («grok 4.20» twice)
            words = list(dict.fromkeys([gname] + [a for a in al if a != gname][:1]
                                       + [a for a in al if " " in a][:1]))
            lines.append("  🔴 %s was NOT started (%s): it starts only when named - by the model's word (%s) or"
                         % (gname, ", ".join(hit), " / ".join(words)))
            lines.append("     by a channel's own name; never through another group, a panel or a default. The "
                         "model's word starts ONE")
            free = [c for c in members if (reg["channels"].get(c) or {}).get("cost") in _NON_PAID_COSTS]
            lines.append("     of them: the first that is ready here%s." % (
                "; if %s cannot run here, the run stops instead of paying for another" % " / ".join(free)
                if free else " (each is PAID per call)"))
        for cname in blocked:
            if cname in shown:
                continue
            lines.append("  🔴 %s was NOT started: it runs only when named directly (%s), never "
                         "through a group," % (cname, "/".join(
                             (reg["channels"][cname].get("aliases") or [cname])[:3])))
            lines.append("     a panel or a default. A group word that used to include it - e.g. "
                         "`--only openrouter` -")
            lines.append("     silently woke it before 2026-08-15.")
        lines.append("-" * 78)
    nof = reg.get("_not_offered") or {}
    if nof:
        # R193 И-2: a voice its own CLI does not offer here - not started, before anything is spent, named or not.
        for cname in sorted(nof):
            seat = sorted(s for s, q in plan.items() if q.get("enabled") and q.get("_seat_for") == cname)
            lines.append("  🔴 %s was NOT started: %s." % (cname, nof[cname]))
            lines.append("     %s" % (
                "%s runs in its place - its fallback, %s (%s)." % (
                    seat[0], (plan[seat[0]].get("model_label") or plan[seat[0]].get("model")),
                    reg["channels"][seat[0]].get("cost", "?")) if seat
                else "Nothing runs in its place; nothing was spent on it."))
        lines.append("-" * 78)
    for c, p in plan.items():
        mark = "RUN " if p["enabled"] else "skip"
        cost = reg["channels"][c].get("cost", "?")
        # The readable name first, the slug in brackets. A plan is read to catch the wrong model
        # before money is spent, and `gemini-3.1-pro` vs `gemini-3.6-flash` differ by one word in
        # the middle of a slug - which is precisely where the eye does not go.
        shown = p.get("model_label") or p.get("model")
        if shown != p.get("model"):
            shown = "%s [%s]" % (shown, p.get("model"))
        # 🔴 `role` WAS A DECORATIVE FIELD UNTIL 2026-08-15 (round 42). Four channels declare it
        # in channels.json, `_decorate` copied it into the plan, and NOTHING then read it - not
        # the dispatcher, not this printout, not report.py. The exact shape of `channels.spark.
        # model` and of the `tools` passthrough this file already records twice: a registry key
        # that reads as configuration and is prose. Printing it is the whole fix, because what
        # it was always FOR is a human deciding who should be in the room - and that decision
        # became a flag in this round, which is what made the omission finally cost something:
        # `--panel cheap` drops kimik3, the only `role: code` seat, and nothing said so.
        lines.append("  [%s] %-12s %-32s model=%s%s%s" % (
            mark, c, p["label"], shown,
            ("  effort=%s" % p["effort"]) if p.get("effort") else "",
            ("  role=%s" % p["role"]) if p.get("role") else ""))
        for w in p["why"]:
            lines.append("           - %s" % w)
        # 🔴 THE PLAN EXPLAINED EVERY SKIP EXCEPT THE ONES THAT MATTER MOST. Found R54 by reading
        # the printout rather than the code: a channel filtered out by a panel says so, a channel
        # blocked by explicit_only says so - but a channel that is simply `enabled: false` in the
        # registry accumulates NO `why` at all, because every writer of that list runs only over
        # channels that were still enabled when it ran. So three channels printed a bare `[skip]`
        # with no reason, one of them the most expensive in the registry, and a reader could not
        # tell "off by default" from "filtered out by your flags" from "broken". Printed here, at
        # display time rather than in the plan data, so no decision depends on it.
        if not p["enabled"] and not p["why"]:
            lines.append("           - off by default in the registry (`enabled: false`)%s"
                         % (" - and `explicit_only`, so ONLY its own name starts it: no group, "
                            "no panel, no default" if p.get("explicit_only")
                            else "; only its own name starts it (`--only <name>`) - a group word, a "
                            "panel or the default skips it"))
        if p["enabled"] and cost == "expensive":
            lines.append("           - cost: EXPENSIVE channel")
        # 🔴 A FALLBACK NOBODY IS TOLD ABOUT IS A SILENT MODEL SUBSTITUTION, and this registry has
        # already paid for one: `--set spark12cont=muse-spark-1.2` ran a whole round on the wrong
        # checkpoint, and the only reason anyone ever found out was the «⚠ MODEL OVERRIDDEN» line.
        # A fallback chain is that same substitution with the vendor pulling the lever instead of a
        # human, so it is printed BEFORE the spend, by name, and the answer records which model
        # actually served. The money half matters too: on the one channel that has this today the
        # primary is free and the fallback is metered, so «it worked» and «it was free» stopped
        # being the same statement.
        if p["enabled"] and p.get("fallback_models"):
            lines.append("           - fallback: if %s errors, OpenRouter tries %s and bills for "
                         "whichever answers. `model_served` in the report says which one did."
                         % (p.get("model"), " then ".join(p["fallback_models"])))
        # R142: the HARNESS-side fallback - another channel, another model, run once after the
        # round. Same reason as the line above: a substitution nobody is told about is silent.
        fbk = p.get("fallback") if p["enabled"] else None
        if fbk and fbk.get("off"):
            lines.append("           - fallback %s: OFF in this run - %s"
                         % (fbk["channel"], fbk["off"]))
        elif fbk:
            if isinstance(fbk.get("skipped"), dict):   # R181 И-4: the free step cannot run here, the paid one stands in
                lines.append("           - %s, so the free step is skipped and this channel's fallback is the PAID "
                             "copy directly - the operator's order Go -> free -> paid API (2026-11-15)"
                             % (fbk["skipped"].get("why") or "%s cannot run here" % fbk["skipped"].get("channel")))
            fslot = plan.get(fbk["channel"]) or {}
            # R163 И-3 (A2, panel r163): the fallback's same-model siblings OTHER than this channel. When this channel
            # is one of them (Step 5 on NVIDIA with its Go copy as the fallback), the line says so, instead of R163's
            # «nothing else here carries that model» printed while this very channel carried it.
            _same = same_voice(reg, fbk["channel"])
            sib = [s for s in _same if s != c and (plan.get(s) or {}).get("enabled")]
            # R172 И-2 (2026-11-02): for FREE channels the operator's in-round rule holds the
            # retry + fallback to the first 25 min of the seat's life, so the plan line names
            # that window instead of «after the round». Paid and subscription channels keep the
            # after-round wording. Branching on the primary channel's cost (not the fallback's)
            # so «free -> paid Go» prints the 25-min rule, which is what actually governs.
            _primary_cost = (reg["channels"].get(c) or {}).get("cost")
            if _primary_cost == "free":
                lines.append("           - fallback: if this channel fails with under %d bytes "
                             "of text (no answer), %s (%s, %s) runs the same brief once, in the "
                             "round within 25 min of this channel's start (operator's rule "
                             "2026-10-31; silence or past 25 min: no fallback)"
                             % (SUBSTANTIAL_BYTES, fbk["channel"],
                                fslot.get("model_label") or fslot.get("model"),
                                reg["channels"][fbk["channel"]].get("cost", "?")))
            else:
                lines.append("           - fallback: if this channel fails with under %d bytes "
                             "of text (no answer), %s (%s, %s) runs the same brief once, after "
                             "the round (up to %s more)"
                             % (SUBSTANTIAL_BYTES, fbk["channel"],
                                fslot.get("model_label") or fslot.get("model"),
                                reg["channels"][fbk["channel"]].get("cost", "?"),
                                fslot.get("timeout")
                                or reg["channels"][fbk["channel"]].get("timeout")
                                or "its own timeout"))
            lines.append("             %s; its answer is its own file. --no-fallback turns it off."
                         % ("- not if %s (the same model) answers in this round (ok, or %d+ "
                            "bytes)" % (" or ".join(sib), SUBSTANTIAL_BYTES)
                            if sib else (
                                "- the same model as this channel, over another transport"
                                if _same_model(p.get("model"), fslot.get("model")) else
                                # R193 И-2: the operator's codex runs GPT-5.6 Sol; its cascade copy asgpt61sol serves
                                # GPT-6.1 Sol - the line said «the same model» above a line naming the other one.
                                "- ANOTHER model than this channel's %s, over another transport (a voice of the same "
                                "cascade)" % p.get("model"))
                            if c in _same else "- nothing else here carries that model"))
            # R186 (2026-11-16): the size rule above does not hold for a stopped run of these kinds
            if p.get("kind") in TIMEOUT_CUT_KINDS:
                lines.append("             - stopped at its %s limit before its end marker = no answer, "
                             "whatever its size (R186)"
                             % (p.get("timeout") or (reg["channels"].get(c) or {}).get("timeout") or "time"))
            # R181 И-2: the second link (routing._second_link) - printed with its price word and its time, like the first
            nxt = fbk.get("then") if isinstance(fbk.get("then"), dict) else None
            if nxt and nxt.get("off"):
                lines.append("           - second link %s: OFF in this run - %s" % (nxt["channel"], nxt["off"]))
            elif nxt:
                nslot = plan.get(nxt["channel"]) or {}
                nreg = reg["channels"].get(nxt["channel"]) or {}
                lines.append("           - second link: if %s fails too (no answer), %s (%s, PAID per call - %s) runs "
                             "the same brief once more, after it (up to %s more) - the operator's order Go -> free -> "
                             "paid API (2026-11-15); never a third"
                             % (fbk["channel"], nxt["channel"], nslot.get("model_label") or nslot.get("model"),
                                nreg.get("cost", "?"), nslot.get("timeout") or nreg.get("timeout") or "its own timeout"))
        # 🔴 THE PRICE LINE USED TO KEY ON THE WORD `expensive`, WHICH ONLY CODEX CARRIES - so the
        # channel that actually ran away printed nothing at all. Measured 2026-08-14: orgpt56terrapro
        # is tagged `metered`, the same word as a $0.10 channel, and billed $12.08 in one round while
        # its plan block showed data/web/tier and no money. Keying on a declared `spend_guard`
        # instead of on a cost WORD is the fix: the guard is the thing that knows a number, and a
        # channel that declares one says so here whatever adjective it also carries.
        sg = p.get("spend_guard") or {}
        if p["enabled"] and sg:
            if sg.get("max_usd_per_review") is not None:
                # 🔴 THE CONDITION IS PART OF THE PROMISE. orgemini37flash, reviewing this the day
                # it shipped: the first wording said "enforced from the vendor's own returned cost
                # meter" for ANY channel declaring a guard, while the enforcement lives only in
                # call_oai_reviewer and only fires when the vendor actually returns `usage.cost`.
                # On a transport that reports no price the line would have promised a ceiling that
                # cannot exist - a plan that reassures is worse than a plan that says nothing. No
                # channel is in that state today; selftest now asserts it stays that way, and this
                # line states the dependency rather than relying on the assertion staying true.
                lines.append("           - spend: ceiling $%.2f per review - a STOP, not a depth "
                             "cap. Enforced only while the vendor returns a cost meter with each "
                             "response; a transport that reports no price cannot be stopped this "
                             "way." % float(sg["max_usd_per_review"]))
            if sg.get("measured_usd"):
                lines.append("           - spend: measured %s" % sg["measured_usd"])
            if sg.get("requires_ack"):
                lines.append("           - spend: THIS CHANNEL NEEDS --accept-spend %s (or "
                             "--accept-spend all). Selecting it is not the same act as "
                             "authorising its bill; --dry-run never needs the flag." % c)
        # Printed for every enabled channel whose model declares one, not only for the alarming
        # ones: a policy line that appears only when something is wrong trains the eye to skip
        # the whole class. Spark's Contributor tier buys its ~12x discount with permission to
        # train on the payload, and that is a fact about the BRIEF, not about the budget.
        if p["enabled"] and p.get("data_policy"):
            lines.append("           - data: %s" % p["data_policy"])
        if p["enabled"]:
            wl = _web_line(p)
            lines.append("           - %s" % wl if wl
                         else "           - web: NONE - this channel answers from training data "
                              "only, treat every dated claim as unverified")
            # What the chosen tier actually did to THIS channel. Igor: «не понятно визуально,
            # чем отличается strategic от Deep». It was not visible because it was not printed,
            # and on four of eleven channels there was nothing to print because the tier was
            # never wired to them. Both halves are fixed; where a tier still changes nothing,
            # the line says so rather than being omitted, because an omitted line reads as
            # "not applicable" and an absent lever reads the same way.
            if p.get("_tier_note"):
                lines.append("           - tier: %s" % p["_tier_note"])
    live = [c for c, p in plan.items() if p["enabled"]]
    lines.append("-" * 78)
    lines.append("  running %d channel(s): %s" % (len(live), ", ".join(live) or "NONE"))
    # 🔴 HOW MANY COMPANIES, NOT HOW MANY CHANNELS. A panel's product is disagreement between
    # independent voices, and this harness reaches ONE vendor by up to six transports - three
    # Geminis through the agy CLI, two through Google directly, one through OpenRouter. When
    # those six agree, that is one opinion reported six times, and a channel count presents it
    # as six. The tally is printed rather than described because the number moves whenever a
    # channel is skipped, and a paragraph in a config file cannot know what --skip was passed.
    if live:
        tally = {}
        for c in live:
            v = channel_vendor(reg, c)
            tally[v] = tally.get(v, 0) + 1
        ranked = sorted(tally.items(), key=lambda kv: (-kv[1], kv[0]))
        lines.append("  from %d vendor(s): %s"
                     % (len(tally), ", ".join("%s %d" % kv for kv in ranked)))
        # 🔴 THE SHARE IS PRINTED ALWAYS; ONLY THE ALARM IS CONDITIONAL. First draft printed the
        # concentration line only above 50%, which meant moving from `cheap` (6/11 = 55%) to
        # `standard` (6/15 = 40%) made the warning DISAPPEAR while the same vendor still held
        # three times the next bloc - and a warning that vanishes reads as "fixed". A reviewer
        # named exactly that. So the number is always visible and only the 🔴 escalates.
        top, n = ranked[0]
        if n > 1:
            lines.append("           - largest bloc: %s holds %d of %d seats (%.0f%%)%s"
                         % (top, n, len(live), 100.0 * n / len(live),
                            ". 🔴 Where those agree, treat it as one voice repeated, not as "
                            "corroboration." if n * 2 >= len(live) else "."))
    if not live:
        lines.append("  !! every channel is disabled - nothing would run")
    return "\n".join(lines)


def _cli_default(path, key, fallback=None):
    """A default declared in the registry, so the flag and the file cannot disagree."""
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh).get(key) or fallback
    except Exception:                                     # noqa: BLE001
        return fallback


def _cli_choices(path, key, with_aliases=False):
    """
    Names declared under `key` in the registry, for an argparse `choices`, or None.

    🔴 THIS EXISTS BECAUSE `--tier` HERE HAD NO `choices` AT ALL, AND THE REGISTRY CLAIMED
    OTHERWISE. `_tiers_doc` in channels.json says «`--tier quick` is now an argparse error naming
    the two that exist, because a silently-accepted dead tier is the decorative-knob defect this
    file keeps recording» - and that was true of orchestrate.py and false of this script, which
    accepted `--tier quick` and printed a plan resolved at the default. One claim, two programs,
    verified in one of them. Found 2026-08-15 by a reviewer who checked the sentence against
    both files instead of against the one it was written about.

    Returns None rather than raising when the registry cannot be read, so that a corrupt file
    still gets you a readable RouteError from the loader a moment later instead of an argparse
    traceback about choices.
    """
    try:
        with open(path, encoding="utf-8") as fh:
            d = json.load(fh).get(key)
        if not isinstance(d, dict):
            return None
        names = [k for k in d if not k.startswith("_")]
        if with_aliases:
            # 🔴 WITHOUT THIS, R43's TIER COLLAPSE WOULD HAVE BROKEN EVERY STORED COMMAND.
            # `strategic` and `deep` became aliases of the single `max` tier; argparse validates
            # against `choices` BEFORE any of our code runs, so a choices list built from the
            # tier KEYS alone would reject `--tier deep` with a bare argparse error and no
            # explanation, in the other project's scripts, at the worst possible moment.
            for k in names[:]:
                for a in (d[k] or {}).get("aliases") or []:
                    if a not in names:
                        names.append(a)
        return sorted(names) or None
    except Exception:                                     # noqa: BLE001
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--registry", default=DEFAULT_REGISTRY)
    ap.add_argument("--route", help="free-text override, e.g. 'не используй Spark'")
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--skip", nargs="*")
    ap.add_argument("--set", dest="sets", nargs="*")
    ap.add_argument("--tier", default=_cli_default(DEFAULT_REGISTRY, "default_tier", "max"),
                    choices=_cli_choices(DEFAULT_REGISTRY, "tiers", with_aliases=True),
                    help="depth per channel. Since 2026-08-15 there is exactly ONE tier and it "
                         "is the ceiling; strategic|deep still parse as aliases of it. Choices "
                         "and the default both come from the registry")
    _pc = _cli_choices(DEFAULT_REGISTRY, "panels")
    # `premium` is offered only when the registry itself was readable: with a corrupt
    # registry _cli_choices returns None so the loader's RouteError stays the answer.
    ap.add_argument("--panel", default=None,
                    choices=(_pc + [PREMIUM_PANEL_NAME]) if _pc else None,
                    help="which reviewers are in the room. Orthogonal to --tier, which is how "
                         "deep each of them goes. Filters DOWN only: unlike --only it never "
                         "enables a channel the registry has off. `premium` prints a pointer "
                         "to the separate premium/premium_panel.py batch+flex script")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--accept-settings", action="store_true",
                    help="accept the transport-affecting changes your settings file makes. Needed "
                         "once after you add or repoint a channel there; a paid round refuses "
                         "until then, so that one write to a file that survives every update "
                         "cannot silently redirect a channel forever")
    a = ap.parse_args()
    # 🔴 LOADING WAS OUTSIDE THE HANDLER, so every refusal the loader is designed to produce came
    # out as a Python traceback. It never showed before because only a corrupt registry could
    # trigger it and nobody ships one; the local overlay made it reachable by a typo in a config
    # file - which is the case where a readable sentence matters most. Caught by running the
    # negative controls, not by reading the code: the three refusals fired correctly and were
    # unreadable, and "it refused" would have looked like a pass in a log.
    try:
        reg = load_registry(a.registry)
        plan = resolve(reg, route=a.route, only=a.only, skip=a.skip, sets=a.sets, tier=a.tier,
                       panel=a.panel)
        # R157 И-5 (F8): today's quota skip, as orchestrate.py's main applies it - sessions read this printout as the
        # live plan, and it printed [RUN ] for a voice that would not start.
        plan = apply_quota_skip(plan, reg, quota_skips(load_quota_state(quota_state_path()),
                                                       datetime.datetime.now(datetime.timezone.utc)),
                                explicitly_named(reg, route=a.route, only=a.only, sets=a.sets))
    except RouteError as e:
        print("ROUTE ERROR: %s" % e)
        return 2
    if a.accept_settings:
        info = reg.get("_overlay") or {}
        if not (info.get("sharp") or []):
            print("Nothing to accept: %s makes no transport-affecting change.\n"
                  "(Quiet settings - how hard a channel thinks, how much it may read, whether it "
                  "is enabled - never need accepting.)" % info.get("path"))
            return 0
        p, digest, items = accept_settings(reg)
        print("ACCEPTED, from %s:" % info.get("path"))
        for cname, field, before, after in items:
            print("  %s.%s: %r -> %r" % (cname, field, before, after))
        print("\nRecorded in %s\nChange any of those and a paid round will refuse again until you "
              "re-run this." % p)
        return 0
    print(json.dumps(plan, ensure_ascii=False, indent=1) if a.json else format_plan(plan, reg))
    return 0


if __name__ == "__main__":
    sys.exit(main())
