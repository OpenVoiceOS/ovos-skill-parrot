# Parrot skill documentation
<!-- agent-hint
covers: the reading order of the Parrot skill pages and a short parrot mode session
source: __init__.py, locale/
generated: no
verify: python3 docs/check_examples.py
see: ../README.md
-->

The Parrot skill makes OpenVoiceOS say your words back to you, in 19 languages.

See the [README](../README.md) to install the skill.

## Quickstart

Say "start parrot". Each sentence that you say then comes back. Say "stop parroting" to stop.

```text
You:    start parrot
Parrot: Parrot mode on
You:    who are you
Parrot: who are you
You:    stop parroting
Parrot: Parrot mode off
```

The replies to "start parrot" and "stop parroting" change, because the skill picks them at random.

## Pages

| Page | What you get there |
|---|---|
| [Voice commands](voice-commands.md) | Each intent, its replies, the repeat rules and the languages |
| [Parrot mode](parrot-mode.md) | How to start and stop parrot mode, and what it repeats |
| [Bus messages](bus-messages.md) | The messages that the skill reads and sends, and the data that it keeps |
