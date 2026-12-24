# Parrot
<!-- agent-hint
covers: what the Parrot skill does, its install, its voice commands and its settings
source: __init__.py, locale/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill says your words back to you. It speaks a sentence that you give. It repeats your earlier sentence or the latest reply of OpenVoiceOS. Its parrot mode echoes each sentence.

## Install

```bash
uv pip install --prerelease=allow ovos-skill-parrot
```

The `--prerelease=allow` flag is necessary because these pages describe the prerelease. The stable release has fewer languages, and it shows the parrot page only on the local device.

Run the command in the environment that runs OpenVoiceOS, then restart OpenVoiceOS. The skill needs no internet connection and no display. The skill ID is `ovos-skill-parrot.openvoiceos`.

## What to say

| You say | Result | It answers |
|---|---|---|
| "say Goodnight, Gracie" | The skill speaks the words after "say". | Your words. |
| "repeat that" | The skill says the latest reply of OpenVoiceOS again, from any skill. | "I said, {tts}" |
| "what did I just say?" | The skill tells you your earlier sentence. | "You just said, {stt}." |
| "did you hear me?" | The skill confirms your earlier sentence. | "Yes." and "You just said, {stt}." |
| "start parrot" | Parrot mode starts. Each sentence comes back. | "Parrot mode on" |
| "stop parroting" | Parrot mode stops. | "Parrot mode off" |

The skill picks one reply at random from the dialog file of the language. To start parrot mode in other languages, say "ativa o modo papagaio" (pt-PT) or "active le mode perroquet" (fr-FR). To ask for your earlier sentence in German, say "was habe ich gerade gesagt?" (de-DE).

## Settings

The skill has no settings.

## Documentation

| Page | What you get there |
|---|---|
| [Voice commands](docs/voice-commands.md) | Each intent, its replies, the repeat rules and the languages |
| [Parrot mode](docs/parrot-mode.md) | How to start and stop parrot mode, and what it repeats |
| [Bus messages](docs/bus-messages.md) | The messages that the skill reads and sends, and the data that it keeps |
| [OVOS technical manual: fun skills](https://openvoiceos.github.io/beta-technical-manual/skill-examples-fun/) | The skill among the other fun skills of OpenVoiceOS |

## Credits

- JarbasAl
- [MatthewScholefield/skill-repeat-recent](https://github.com/MatthewScholefield/skill-repeat-recent), for the repeat commands
- [MycroftAI/skill-speak](https://github.com/MycroftAI/skill-speak), for the "say" command

## License

[Apache-2.0](LICENSE)
