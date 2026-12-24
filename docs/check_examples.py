#!/usr/bin/env python3
"""Compare the tables and lists of README.md and docs/ with the source files."""
import ast
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EN = ROOT / "locale" / "en-US"
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL", "da-DK",
           "kab", "hi-IN", "bn-IN", "mwr"]
errors = []
checked = 0


def check(ok, what):
    global checked
    checked += 1
    if not ok:
        errors.append(what)


def lines(path):
    return [l.strip() for l in path.read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")]


def page(name):
    return (ROOT / name).read_text(encoding="utf-8")


def section(text, heading):
    return re.split(r"^## ", text.split(f"## {heading}\n", 1)[1], maxsplit=1, flags=re.M)[0]


def rows(text):
    table = [[c.strip() for c in l.strip().strip("|").split("|")]
             for l in text.splitlines() if l.startswith("|")]
    return table[2:]


def quoted(text):
    return re.findall(r'"([^"]*)"', text)


def normal(text):
    return "".join(c for c in unicodedata.normalize("NFD", text.lower())
                   if unicodedata.category(c) != "Mn" and c not in "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~")


def expand(template):
    """All sentences of a template with (a|b) and [optional] parts."""
    m = re.search(r"\(([^()]*)\)|\[([^\[\]]*)\]", template)
    if not m:
        return [" ".join(template.split())]
    options = m.group(1).split("|") if m.group(1) is not None else [m.group(2), ""]
    return [s for o in options for s in expand(template[:m.start()] + o + template[m.end():])]


def matches(intent_file, sentence):
    said = " ".join(normal(sentence).split())
    for line in lines(intent_file):
        for variant in expand(line):
            pattern = ".+".join(re.escape(normal(p)) for p in re.split(r"\{\w+\}", variant))
            if re.fullmatch(pattern, said):
                return True
    return False


source = (ROOT / "__init__.py").read_text(encoding="utf-8")
tree = ast.parse(source)
handled, subscribed = set(), set()
for node in ast.walk(tree):
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "intent_handler":
        handled.add(node.args[0].value)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "add_event":
        subscribed.add(node.args[0].value)

readme = page("README.md")
index = page("docs/index.md")
voice = page("docs/voice-commands.md")
mode = page("docs/parrot-mode.md")
bus = page("docs/bus-messages.md")
dialogs = {l for f in EN.glob("*.dialog") for l in lines(f)}

# intents
intent_rows = rows(section(voice, "Intents"))
listed = [r[0].strip("`") for r in intent_rows]
check(set(listed) == handled == {f.name for f in EN.glob("*.intent")},
      f"intent table {sorted(listed)} differs from handlers {sorted(handled)}")
for row in intent_rows:
    name = row[0].strip("`")
    for example in quoted(row[1]):
        check(matches(EN / name, example), f"{name} has no line for {example!r}")
    for reply in quoted(row[3]):
        check(reply in dialogs, f"no en-US dialog line {reply!r}")

# README "What to say"
what = section(readme, "What to say")
for row in rows(what):
    for example in quoted(row[0]):
        check(any(matches(f, example) for f in EN.glob("*.intent")), f"no intent line for {example!r}")
    for reply in quoted(row[2]):
        check(reply in dialogs, f"no en-US dialog line {reply!r}")
for sentence, lang in re.findall(r'"([^"]+)" \((\w\w-\w\w)\)', what):
    check(any(matches(f, sentence) for f in (ROOT / "locale" / lang).glob("*.intent")),
          f"no {lang} intent line for {sentence!r}")

# replies quoted in prose
for text in (section(voice, "Which sentence and reply the skill repeats"), section(mode, "Start"),
             section(mode, "Stop").split("Parrot mode also ends", 1)[1]):
    for reply in quoted(text):
        check(reply in dialogs or any(matches(f, reply) for f in EN.glob("*.intent")),
              f"{reply!r} is not a dialog line or an intent sentence")

# quickstart session
session = index.split("```text\n", 1)[1].split("```", 1)[0]
for line in session.splitlines():
    who, said = (p.strip() for p in line.split(":", 1))
    if who == "You":
        heard = said
        if said.startswith(("start", "stop")):
            check(any(matches(f, said) for f in EN.glob("*parrot.intent")), f"no intent line for {said!r}")
    else:
        check(said == heard or said in dialogs, f"the skill does not say {said!r}")

# slot blacklist
items = re.findall(r"^- `(.+)`$", section(voice, "Say a sentence"), flags=re.M)
check(items == lines(EN / "sentence.blacklist"), f"blacklist list {items}")

# stop and parrot vocabularies
stop_text = section(mode, "Stop")
for voc in ("stop_keyword.voc", "parrot_keyword.voc"):
    item = next(l for l in stop_text.splitlines() if l.startswith("- ") and voc in l)
    words = re.findall(r"`([^`]+)`", item)[1:]
    check(words == lines(EN / voc), f"{voc}: page has {words}")


def has(voc, sentence):
    return any(re.search(r"\b" + re.escape(normal(v)) + r"\b", normal(sentence))
               for l in lines(voc) for v in expand(l))


none_stop = []
for locale in sorted((ROOT / "locale").iterdir()):
    sentences = [s for l in lines(locale / "stop_parrot.intent") for s in expand(l)]
    left = [s for s in sentences
            if not (has(locale / "stop_keyword.voc", s) and has(locale / "parrot_keyword.voc", s))]
    print(f"{locale.name}: {len(left)} of {len(sentences)} stop_parrot sentences lack a stop or parrot word")
    if len(left) == len(sentences):
        none_stop.append(locale.name)
    if locale.name == "en-US":
        documented = quoted(stop_text.split("do not have the two things", 1)[1]
                            .split("Parrot mode also ends", 1)[0])
        check(sorted(documented) == sorted(left), f"page lists {documented}, the files give {left}")
named = re.search(r"In (.+?), no line of", stop_text).group(1)
check(sorted(re.findall(r"\w\w-\w\w", named)) == none_stop, f"page names {named}, the files give {none_stop}")
for example in quoted(stop_text.split("For example, say", 1)[1].split("Each language", 1)[0]):
    check(has(EN / "stop_keyword.voc", example) and has(EN / "parrot_keyword.voc", example),
          f"{example!r} does not stop parrot mode")

# languages
shipped = {d.name for d in (ROOT / "locale").iterdir() if (d / "speak.intent").is_file()}
for lang in shipped:
    missing = handled - {f.name for f in (ROOT / "locale" / lang).glob("*.intent")}
    check(not missing, f"{lang} misses {missing}")
table = rows(section(voice, "Languages"))
expected = LEADERS + sorted(shipped - set(LEADERS))
check([r[0] for r in table] == expected, f"language order differs from {expected}")
for lang, supported in table:
    check((supported == "yes") == (lang in shipped), f"{lang} marked {supported}")
check(f"in {len(shipped)} languages" in index, f"index does not say {len(shipped)} languages")

# subscriptions and time limits
read = section(bus, "Messages that the skill reads").split("The base classes", 1)[0]
names = {r[0].strip("`") for r in rows(read)}
check(names == subscribed, f"page lists {names}, the code subscribes to {subscribed}")
for seconds in ("120", "60"):
    check(re.search(rf"[<>] {seconds}\b", source) and f"{seconds} seconds" in voice,
          f"{seconds} second limit differs")

print(f"compared {checked} items with __init__.py and locale/")
for error in errors:
    print(f"DIFF: {error}")
sys.exit(1 if errors else 0)
