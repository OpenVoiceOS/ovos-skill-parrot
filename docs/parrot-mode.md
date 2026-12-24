# Parrot mode
<!-- agent-hint
covers: how parrot mode starts, what it repeats, how it stops, and its GUI page
source: __init__.py, locale/, gui/qt5/parrot.qml
generated: no
verify: python3 docs/check_examples.py
see: voice-commands.md, bus-messages.md
-->

Parrot mode makes the skill say each of your sentences back to you. This page tells you how to use it.

## Start

Say "start parrot", "parrot mode on" or "repeat everything you hear". The skill answers with a line of `parrot_start.dialog`, for example "Parrot mode on".

Parrot mode belongs to one session. A HiveMind satellite that has its own session has its own parrot mode.

## What the skill repeats

While parrot mode is on, the skill takes part in the converse step of OpenVoiceOS. It speaks each sentence that this step gives to it, unless the sentence [stops parrot mode](#stop).

The default `intents.pipeline` of OpenVoiceOS puts the converse step before the intent engines. Thus a sentence such as "what did I just say?" comes back as speech, and it does not run its intent.

## Stop

A sentence ends parrot mode when it has two things:

- A word or phrase from `stop_keyword.voc`. The en-US words are `abort`, `cancel`, `disable`, `disengage`, `off`, `offline` and `stop`.
- A word or phrase from `parrot_keyword.voc`. The en-US words are `parrot`, `parroting`, `repeating everything`, `repeating me` and `repeating what i say`.

For example, say "stop parroting", "parrot off" or "stop repeating me". Each language has its own two files.

Two en-US lines of `stop_parrot.intent` do not have the two things. The skill repeats them back while parrot mode is on, with the default pipeline:

- "quit parroting"
- "stop copying me"

Other languages have more lines like these. In pt-BR, it-IT and pl-PL, no line of `stop_parrot.intent` has the two things. The default pipeline puts the stop step before the converse step. Thus the stop command of OpenVoiceOS also works in these languages. This limit is [issue #194](https://github.com/OpenVoiceOS/ovos-skill-parrot/issues/194).

Parrot mode also ends in these cases:

- The OpenVoiceOS stop command reaches the skill. The skill reports that it can stop while parrot mode is on.
- OpenVoiceOS deactivates the skill.

The skill then answers with a line of `parrot_stop.dialog`, for example "Parrot mode off". When parrot mode is off and `stop_parrot.intent` matches, the skill answers "I am not in parrot mode".

By default, the converse step offers a sentence only to a skill that was in use during the last 300 seconds. Each sentence that the skill repeats starts this time again. The key `skills.converse.timeout` of the OpenVoiceOS configuration sets this limit.

After a longer silence, the skill does not repeat your sentences, and it does not say that parrot mode is off. Say "start parrot" to continue. The parrot mode flag stays on. Thus the echo also starts again after another intent of this skill, such as "repeat that".

## Screen

When parrot mode starts, the skill sends the GUI page `parrot` to the session that asked. When parrot mode stops, the skill releases the page.

The repository has the page in Qt5 QML, in `gui/qt5/parrot.qml`. It loads `parrot.html`, which draws a parrot.

---
[← Prev](voice-commands.md) · [Home](index.md) · [Next →](bus-messages.md)
