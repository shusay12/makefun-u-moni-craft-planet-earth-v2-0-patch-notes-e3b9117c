# Planet Earth v2.0 Patch Notes

[![make.fun](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/competitions/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/shusay12/makefun-u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/rank.svg)](https://make.fun/competitions/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/shusay12/makefun-u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/reward.svg)](https://make.fun/competitions/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

Entry for the [make.fun bounty "Planet Earth v2.0 Patch Notes"](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?ref=susay21) — one Python program that writes a single dry, changelog-voiced patch note for Planet Earth v2.0: a fix for the bug where Monday shipped before the weekend had finished loading.

## How it works

`main.py` (stdlib only, deterministic) writes one line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT`), enforcing the kit gate first: UTF-8 text of 1–180 characters, not only whitespace, on a single line.

```sh
python3 main.py
```

Verified: two runs produce byte-identical `entry.txt`.
