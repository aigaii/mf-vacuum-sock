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

Follow-up QA pass (independent re-check): the shipped asset was re-read
and re-measured from scratch -- 1024x1024, 407,477 bytes, wordless, one
vacuum and one sock with the dust bunny between them -- and running this
script from an unrelated working directory into a not-yet-existing nested
output path reproduced the asset byte-for-byte. Probing the failure paths
turned up three rough edges, fixed below: an empty $ENTRY_OUTPUT or a
destination that is a directory died with a confusing traceback (and the
directory case stranded the sibling temp file), and a PNG truncated
inside its IHDR raised a bare struct.error instead of a plain message.
Bad destinations now fail with one clear line on stderr, the temp file
is cleaned up, and short files are rejected before unpacking.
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
    # Signature (8) + chunk length (4) + "IHDR" (4) + width/height (8):
    # anything shorter is truncated and cannot carry dimensions.
    if len(data) < 24:
        raise ValueError(f"entry.png is truncated ({len(data)} bytes, no full IHDR)")
    if data[12:16] != b"IHDR":
        raise ValueError("first PNG chunk is not IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED:
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")


def main() -> int:
    source = Path(__file__).resolve().parent / "assets" / "entry.png"
    data = source.read_bytes()
    check_png(data)

    raw_dest = os.environ.get("ENTRY_OUTPUT", "/output/entry.png").strip()
    if not raw_dest:
        raise ValueError("ENTRY_OUTPUT is set but empty; unset it or give a path")
    dest = Path(raw_dest)
    if dest.is_dir():
        raise ValueError(f"output path {dest} is a directory, not a file")
    dest.parent.mkdir(parents=True, exist_ok=True)
    # Write via a sibling temp file so a crash mid-write can never leave a
    # truncated entry.png behind for the harness to pick up.
    tmp = dest.with_name(dest.name + ".tmp")
    try:
        tmp.write_bytes(data)
        tmp.replace(dest)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise

    written = dest.read_bytes()
    check_png(written)
    if written != data:
        raise ValueError("written entry.png does not byte-match the asset")
    print(f"wrote {dest} ({len(written)} bytes, 1024x1024 PNG)")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
