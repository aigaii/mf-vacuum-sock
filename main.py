"""Wordless Standoff: Robot Vacuum vs. One Stubborn Sock.

How the picture was chosen (conceived and compared in this session):

Three distinct concepts were drafted and generated as candidates:

1. Floor-level side duel, photoreal: a round robot vacuum on the left and
   one striped sock standing upright on the right of a woven rug, blind
   stripes of noon sun raking the gap, a dust bunny tumbling between them.
2. Flat graphic poster from a high three-quarter angle: the round rug as a
   dusty western main street, long hard shadows, minimal furniture shapes.
3. Over-the-shoulder from behind the sock: the sock looms in the foreground
   while a black vacuum with glowing sensor eyes advances head-on.

Concept 2 read well at thumbnail size but its shadows broke into odd
geometric wedges and the vacuum shrank to a minor prop, so the tension
drained out of it. Concept 3 had the best sensor "eyes", but the sock's
back filled the frame like a foot and a stray dog toy crept in at the edge,
muddying the two-rival joke. Concept 1 landed the gag at a glance -- two
rivals, empty rug between them, dust-bunny tumbleweed -- except the vacuum
was cropped by the left edge. An edit asking for more room still clipped
it, so the scene was regenerated wider with both subjects fully in frame.

The final picture, as it actually looks: a low, wide shot across a
terracotta woven rug in warm noon light. Left of centre sits one whole
round white robot vacuum, blue sensor slit glowing toward its opponent,
dust puffing at its base. Right of centre, one lone grey sock with navy
and rust stripes stands upright on tiptoe, toe pointed at the vacuum,
refusing to budge, its long shadow raking toward the viewer. Between them
a small dust bunny sits in a stripe of window-blind sunlight like a
tumbleweed that picked the wrong street; a sofa and a potted plant blur in
the background. No text anywhere. The 1024x1024 source was palette-
quantized to a PNG under the 1 MiB gate (octree quantization kept the blue
sensor glow that median-cut had dulled).

This program copies the bundled assets/entry.png to /output/entry.png
(or $ENTRY_OUTPUT) via a sibling temp file replaced into place, verifying
the PNG signature, IHDR dimensions, size limit, and a byte-for-byte match
after writing.
"""

import os
import struct
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024
EXPECTED = (1024, 1024)


def check_png(data: bytes) -> None:
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over {MAX_BYTES}")
    if not data.startswith(PNG_MAGIC):
        raise ValueError("entry.png does not start with the PNG signature")
    if data[12:16] != b"IHDR":
        raise ValueError("first PNG chunk is not IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED:
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")


def main() -> int:
    source = Path(__file__).resolve().parent / "assets" / "entry.png"
    data = source.read_bytes()
    check_png(data)

    dest = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    dest.parent.mkdir(parents=True, exist_ok=True)
    # Write via a sibling temp file so a crash mid-write can never leave a
    # truncated entry.png behind for the harness to pick up.
    tmp = dest.with_name(dest.name + ".tmp")
    tmp.write_bytes(data)
    tmp.replace(dest)

    written = dest.read_bytes()
    check_png(written)
    if written != data:
        raise ValueError("written entry.png does not byte-match the asset")
    print(f"wrote {dest} ({len(written)} bytes, 1024x1024 PNG)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
