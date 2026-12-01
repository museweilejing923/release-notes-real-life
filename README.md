# release-notes-real-life

[![make.fun · u-mgwals-release-notes-from-real-life-d5b2f040](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)
[![rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/museweilejing923/release-notes-real-life/rank.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)
[![reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/museweilejing923/release-notes-real-life/reward.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)

The entry:

> v1.0.4: Patched the 3 a.m. wake-up to arrive at 3:00 sharp; the staring-at-the-ceiling module remains fully supported.

118 characters, limit 160.

A flat changelog voice reports the 3 a.m. wake-up patched to arrive at 3:00 sharp, while the staring-at-the-ceiling module remains fully supported. The note reads like a real release note — factual, unflattering, and pleased with a fix that changes nothing that matters — and the funniest phrase lands last, with no explanation owed. The concrete hour and the named module make the joke fit this habit and no other.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and validates it before writing anything. The version tag and the required subject phrases live in named constants (`VERSION_PREFIX`, `SUBJECT_WORDS`), so the subject validator checks against a single source of truth instead of repeating string literals. Three validator functions check the line's shape — including that it encodes cleanly as UTF-8, as the gate requires — its version-tagged subject wording, and its closing punchline; the first failure prints its reason to stderr and stops with exit code 1, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, at most 160 characters, no control characters, encodable as UTF-8
- `validate_subject` — opens with `VERSION_PREFIX` ("v1.0.4:"), keeps every phrase in `SUBJECT_WORDS` ("3 a.m.", "staring-at-the-ceiling")
- `validate_punchline` — ends with "fully supported."
