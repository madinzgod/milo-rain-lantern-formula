#!/usr/bin/env python3
"""Entry for make.fun's "Scene-Locked: The Milo Animation Formula" bounty.

Writes the formula — character lock, sound lock, workflow with settings,
and the scene-by-scene application for Milo the Orange Cat and the Rain
Lantern — to /output/entry.txt (gate: 1-1000 characters).
"""

import os

TEXT = (
    "MILO FORMULA: paste both LOCK blocks verbatim into every shot prompt; vary only the action.\n"
    "CHARACTER LOCK: 'Milo, small orange tabby, amber eyes, white chest patch, nicked left ear, red "
    "collar with brass bell; head one-third of body; soft 3D render, damp fur.' Seed 4177; stills "
    "A1-A3 plus IP-Adapter 0.8 every shot. Negative: no second cat, collar change, dry fur, style shift.\n"
    "SOUND LOCK: rain loop -18 dB throughout; lantern hum, 120 Hz sine, under dialogue; score solo "
    "cello, D minor, 60 BPM; Milo silent except one meow in scene 5; narrator warm female, close mic.\n"
    "WORKFLOW: Kling, 24 fps, 832x480, CFG 7, 30 steps, motion 0.65; then DaVinci grade: teal shadows, "
    "amber highlights, LUT RainLantern at 85%, grain 0.2.\n"
    "SCENES: 1 rainy street, low tracking shot: Milo shakes off rain under an awning. 2 alley close-up: "
    "lantern glow first seen in a puddle. 3 doorstep: paw taps the glass, hum swells. 4 rooftop run, "
    "bell ringing over rain. 5 wide dawn shot: rain stops, lantern lit, one meow."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
