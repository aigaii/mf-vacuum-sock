# mf-vacuum-sock

[![make.fun · u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![rank](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/aigaii/mf-vacuum-sock/rank.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![reward](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/aigaii/mf-vacuum-sock/reward.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)

An image entry for the make.fun bounty "Wordless Standoff: Robot Vacuum vs. One Stubborn Sock".

## The picture

High noon on a terracotta living-room rug. One round white robot vacuum, blue sensor slit glowing, dust puffing at its base, faces down the only opponent it cannot digest: a lone grey sock with navy and rust stripes, standing upright on tiptoe and refusing to budge. Between them, in a stripe of window-blind sunlight, a dust bunny sits like a tumbleweed that rolled into the wrong street. The sock's long shadow rakes toward the viewer; a sofa and a potted plant blur behind. No text — the duel explains itself.

Three stagings were generated and compared (floor-level side duel, flat poster from above, over-the-sock's-shoulder); the side duel won once it was regenerated wide enough to keep the whole vacuum in frame. The full comparison is recorded in `main.py`'s docstring.

## How it works

`main.py` copies the bundled `assets/entry.png` (1024×1024 PNG, 407,477 bytes) to `/output/entry.png`, writing via a sibling temp file replaced into place. It verifies the PNG signature, IHDR dimensions, the 1 MiB size limit, and a byte-for-byte match after writing. A bad destination (empty `ENTRY_OUTPUT`, a directory, an unwritable path) fails with one clear error line and no stray temp file. Set `ENTRY_OUTPUT` to write elsewhere for local testing. No dependencies; run it with `python3 main.py`.
