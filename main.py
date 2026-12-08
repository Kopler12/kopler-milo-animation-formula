#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the complete, followable formula (<=1000 chars, the gate limit)
to /output/entry.txt. Standard library only.
"""
import os

ENTRY = (
    "MILO SCENE-LOCK FORMULA\n"
    "LOCKS, verbatim in every prompt: Milo - orange tabby, amber eyes, cream "
    "muzzle/chest, torn LEFT ear, red collar, brass bell, stocky, head=1/3 body. "
    "Lantern - squat brass, etched fish, 2700K amber glow, fixed size. Style: "
    "painted 2D, teal-grey rain, lantern = only warm light.\n"
    "TEMPLATE: [LOCKS]+S{n}:{place; weather; ONE beat}+camera{shot, 35mm, slow "
    "move}. NEG: new markings, collar recolour, extra cats, text, glow shift.\n"
    "CHAIN: freeze approved hero frames, seed+refs -> keyframe img2img denoise .35, "
    "char-LoRA .8, IP-Adapter .7, CFG7 -> animate first->last, 24fps, motion .55 -> "
    "ear/collar/glow drift = reshoot shot only.\n"
    "SCENES: 1 rain street: shakes dry under awning, lantern dark. 2 nudges lantern: "
    "first flicker. 3 glow steadies, moths, rain eases. 4 carries it home past "
    "puddles. 5 dawn: lantern by sleeping Milo, glow fades last.\n"
    "SOUND, same stems: rain bed -18dB; bell only on head-turns; 120Hz hum under "
    "glow; music only S4 (piano 72bpm). QC: hero check per scene."
)


def measure_formula(text):
    # My own pre-flight ruler: count characters the way the gate will,
    # after a strict UTF-8 round trip, so a stray unencodable glyph or a
    # silent length creep fails loudly here instead of at submission.
    encoded = text.encode("utf-8")
    decoded = encoded.decode("utf-8")
    if decoded != text:
        raise ValueError("formula did not survive a UTF-8 round trip")
    return len(decoded)


def main():
    size = measure_formula(ENTRY)
    assert 1 <= size <= 1000 and ENTRY.strip()
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    # Read the finished file back and demand it matches the in-memory
    # formula character for character; a partial write is worse than none.
    with open(target, "r", encoding="utf-8") as fh:
        on_disk = fh.read()
    if on_disk != ENTRY:
        raise IOError("entry.txt on disk differs from the formula")
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
