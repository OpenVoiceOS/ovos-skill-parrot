# Voice commands
<!-- agent-hint
covers: the intents of the skill, their replies, the repeat rules and the supported languages
source: __init__.py, locale/
generated: no
verify: python3 docs/check_examples.py
see: parrot-mode.md, bus-messages.md
-->

This page lists what you can say to the Parrot skill and what it answers.

## Intents

Each intent has a `.intent` file in `locale/<lang>/`. The examples and the replies below are from `locale/en-US/`.

| Intent file | Example | What the skill does | Replies |
|---|---|---|---|
| `speak.intent` | "say Goodnight, Gracie" | Speaks the words in the `{sentence}` slot. | Your words. |
| `repeat_tts.intent` | "repeat that" | Says the latest reply of OpenVoiceOS again, from any skill. | "I just said, {tts}" or "I said, {tts}" |
| `repeat_stt.intent` | "what did I just say?" | Tells you your earlier sentence. | "You just said, {stt}." or "You said, {stt}." |
| `did_you_hear_me.intent` | "did you hear me?" | Confirms your earlier sentence. | "Yes." or "Yeah.", then "You just said, {stt}." |
| `start_parrot.intent` | "start parrot" | Turns [parrot mode](parrot-mode.md) on. | "Parrot mode on" |
| `stop_parrot.intent` | "stop parroting" | Turns parrot mode off. | "Parrot mode off" or "I am not in parrot mode" |

The dialog files `parrot_start.dialog` and `parrot_stop.dialog` hold more replies than the table shows. The skill picks one line of a dialog file at random.

## Say a sentence

`speak.intent` has lines such as `say {sentence}`, `repeat {sentence}` and `speak {sentence} after me`. The skill speaks the value of the slot.

The file `sentence.blacklist` lists values that the slot must not take. The en-US list is:

- `that`
- `it`
- `what i (just |)said`
- `what you (just |)said`
- `what you (just |)told me`

With this list, "repeat that" asks for the latest reply and not for the word "that".

## Which sentence and reply the skill repeats

The skill keeps these values for each session:

- Your latest sentence and the sentence before it.
- The latest reply, from the latest `speak` message. The replies of this skill count too.

A question such as "what did I just say?" is your latest sentence. Thus the skill answers with the sentence before it.

When the session has no earlier sentence or no reply, the `{stt}` or `{tts}` part of the answer is empty. When the skill has no record of the session, `nothing.dialog` fills that part with "nothing".

"did you hear me?" has a different answer when the session has no earlier sentence. The skill says, for example, "No, I didn't hear you." and then "Can you repeat that?". Then it opens the microphone again.

### Time limits

- `repeat_stt` answers "A while ago you said, {stt}." or "The last thing you said was {stt}." when the stored time is more than 120 seconds old.
- `did_you_hear_me` says "Yes." only when the stored time is less than 60 seconds old.

The stored time is the time of your latest sentence. A spoken question is that sentence. Thus a spoken question normally gets the recent answer, also when the earlier sentence is old. This limit is [issue #195](https://github.com/OpenVoiceOS/ovos-skill-parrot/issues/195).

## Languages

The skill has all six intents in each language that this table marks as supported.

| Language | Supported |
|---|---|
| pt-PT | yes |
| pt-BR | yes |
| es-CO | yes |
| fr-FR | yes |
| it-IT | yes |
| de-DE | yes |
| nl-NL | yes |
| da-DK | yes |
| kab | yes |
| hi-IN | no |
| bn-IN | no |
| mwr | no |
| ca-ES | yes |
| en-US | yes |
| es-ES | yes |
| eu-ES | yes |
| fa-IR | yes |
| gl-ES | yes |
| oc-FR | yes |
| pl-PL | yes |
| ru-RU | yes |
| sv-SE | yes |

---
[← Prev](index.md) · [Home](index.md) · [Next →](parrot-mode.md)
