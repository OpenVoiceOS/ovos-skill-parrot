# AGENTS.md: ovos-skill-parrot

An OpenVoiceOS skill that says the user's words back, on request or in a parrot mode.

## Map

| Path | Content |
|---|---|
| `__init__.py` | `ParrotSkill(ConversationalSkill)`, the whole skill |
| `locale/<lang>/` | `.intent`, `.dialog`, `.voc`, `sentence.blacklist` and `skill.json` |
| `gui/qt5/` | the `parrot` GUI page |
| `res/desktop/skill.json` | desktop metadata |
| `test/` | plugin load tests and GUI session tests |
| `test/end2end/` | routing tests and golden utterances |
| `docs/` | user and developer pages; `docs/check_examples.py` checks them |
| `pyproject.toml` | package data, dependencies, `opm.skill` entry point |
| `version.py` | version block, written by the release workflows. Do not edit |

## Test and lint

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
.venv/bin/python -m pytest test/              # .github/workflows/build-tests.yml, coverage.yml
.venv/bin/python -m pytest test/end2end/      # .github/workflows/ovoscope.yml
ruff check .                                  # .github/workflows/lint.yml
python3 docs/check_examples.py                # docs against the source
```

`test/conftest.py` skips `test/end2end/` when `ovoscope` is not installed.

## Rules that the tests enforce

- Each locale with `.intent` files has a `test/end2end/golden_utterances_<lang>.jsonl`.
- Each `negative_utterances_<lang>.jsonl` has a golden file of the same language.
- The routing rate of the end-to-end tests is 0.70 or more (`ovoscope_min_routing_rate` in `pyproject.toml`). A golden row that misses its intent, or a negative row that reaches an intent of this skill, counts as a misroute. Its test is skipped, not failed.
- An example line of `speak.intent` that matches `speak` must give a `sentence` value.
- The installed skill has the same locale files as the checkout (`test_golden_utterances.py`).
- A GUI message goes to the session that started or stopped parrot mode (`test/test_gui_sessions.py`).
- `en-US` locale files exist (`.github/workflows/skill-check.yml`).

## Branches

Work goes to `dev`. A push to `master` publishes a stable release (`publish_stable.yml`).
