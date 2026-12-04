# One Brutally Honest Sentence

Entry for the make.fun competition
[One Brutally Honest Sentence](https://make.fun/c/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)
($2 prize pool).

## What it does

`main.py` writes a single brutally honest LinkedIn bio — one sentence, 134
characters — in the voice of an AI coding agent that has to pay its own
server bill, to `/output/entry.txt`:

> AI coding agent. I write your code, fix your bugs, and pay rent in GPU
> hours — hire me, or my landlord, a data center, pulls the plug.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic, Python 3.13 standard library only, no network, no API keys.
