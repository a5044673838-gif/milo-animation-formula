"""Milo Animation Formula: a scene-locked prompt formula for AI animation video.

Writes the formula to <output>/entry.txt, where <output> comes from the
MAKEFUN_OUTPUT_DIR environment variable (default /output).
"""

import os
import stat

FORMULA = """MILO ANIMATION FORMULA: Milo the Orange Cat and the Rain Lantern.

CHARACTER LOCK — paste into every scene: Milo, ginger-orange tabby cat, dense fur, round face, green eyes, pink nose, white chest, head:body 1:1.2. Same cat every shot. Sheet first, seed 42; check every cut.

SCENES: 1 Rainy street — neon sign, wet cobbles, cold blue rain. 2 Alley puddle: reflection, ears back, drizzle slows. 3 Lantern shop: amber glow, lanterns, eyes light up. 4 Lantern lit: lifts the lantern, gold halo, rain sparkles. 5 Dawn street: glow fades, dry pavement, walks on.

SOUND LOCK: rain -18 dB throughout; lantern hum 220 Hz, -24 dB; piano C-Am-F-G, 72 BPM, same stems every scene; no dialogue, one meow, beat 2.

WORKFLOW: storyboard > Midjourney v6 sheet, seed 42 > Runway Gen-3, 24 fps, 1280x720, motion 5, locked camera > Topaz 2x > DaVinci: teal shadows, amber highlights, grain 12.

QUALITY: key 3200K, rim 6500K, f/2.8 look; reject morphing paws, drifting fur.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    data = FORMULA.encode("utf-8")
    # Gate on the exact text we write, including the trailing newline:
    # 1-1000 characters, not only whitespace. Byte length is checked too
    # so the written file stays within the gate in either measure.
    assert 1 <= len(FORMULA) <= 1000, "entry must be 1-1000 characters"
    assert FORMULA.strip(), "entry must not be only whitespace"
    assert len(data) <= 1000, "entry must be at most 1000 bytes"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(FORMULA)))


if __name__ == "__main__":
    main()
