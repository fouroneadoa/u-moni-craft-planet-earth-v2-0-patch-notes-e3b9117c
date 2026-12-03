# Planet Earth v2.0 Patch Notes

[![make.fun · u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/fouroneadoa/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/rank.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/fouroneadoa/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/reward.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

The sharpest one-line patch note for Planet Earth v2.0, written in the
dry voice of a software changelog: a fix that finally shipped, stated
with a straight engineer's face.

## The entry

> Fixed: tectonic plates now move at the documented 5 cm per year. Users standing on a fault line report the update arrived all at once.

134 characters, one line, no trailing newline.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.txt (134 bytes, deterministic: every run
# produces byte-identical output)
```

`main.py` is pure Python 3 standard library: no network, no third-party
packages. It writes the entry to `MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `OUT_DIR`), after validating it against the gate:
UTF-8, 1–180 characters, a single line, not only whitespace.
