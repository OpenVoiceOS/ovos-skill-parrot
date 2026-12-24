# Bus messages
<!-- agent-hint
covers: the bus messages that the skill reads and sends, and the data that it keeps
source: __init__.py, test/test_gui_sessions.py
generated: no
verify: python3 docs/check_examples.py
see: parrot-mode.md, voice-commands.md
-->

This page is for developers who read the message bus of a device that runs the skill.

## Messages that the skill reads

The skill code subscribes to these two messages. It reads them for each session, also when you do not speak to this skill.

| Message | Field | What the skill does |
|---|---|---|
| `recognizer_loop:utterance` | `utterances`, first item | Stores your sentence and the time. |
| `speak` | `utterance` | Stores the reply and the time. |

The base classes of `ovos-workshop` subscribe to more messages. These messages end parrot mode:

| Message | What the skill does |
|---|---|
| `ovos-skill-parrot.openvoiceos.stop` | Stops parrot mode of the session. |
| `ovos.stop` | Stops parrot mode of the session. |
| `ovos-skill-parrot.openvoiceos.deactivate` | Stops parrot mode of the session. |

## Messages that the skill sends

The skill speaks through the `speak` methods of `ovos-workshop`. For the screen, its GUI calls put these messages on the bus:

| Message | When |
|---|---|
| `gui.value.set` | Parrot mode starts or stops. The field `running` is `true` or `false`. |
| `gui.page.show` | Parrot mode starts. |
| `gui.clear.namespace` | Parrot mode stops. |
| `mycroft.gui.screen.close` | Parrot mode stops. |

The skill has one set of GUI data for all sessions. Thus, when two sessions are in parrot mode, the stop of the second session can send no `gui.value.set`.

## Data that the skill keeps

The skill keeps one record for each session, in memory:

- The latest two sentences.
- The latest reply.
- The time of the latest sentence and of the latest reply.
- The parrot mode flag.

The skill does not write this record to a file. A restart of OpenVoiceOS clears it.

---
[← Prev](parrot-mode.md) · [Home](index.md)
