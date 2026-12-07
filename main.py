#!/usr/bin/env python3
"""AI Video Formula for Animation - writes the formula to /output/entry.txt.

Stdlib only, no network. The formula text is authored in this file.
"""

import os

ENTRY = """AI VIDEO FORMULA
TEMPLATE: "[STYLE] [CHARACTER] in [SETTING], [ACTION], [LIGHT], [CAMERA]. seed 424242, 9:16, 24fps"
CHARACTER: Paste verbatim each scene: "Milo, small orange tabby, big green eyes, blue knitted scarf." Seed 424242 + one reference image (front 3/4) as each scene's first frame.
TOOLS: Midjourney stills > Runway Gen-4 / Pika 2.2 video > ElevenLabs voice > CapCut edit.
SETTINGS: 9:16, 1080x1920, 24fps, Pixar-style 3D, soft warm light, motion 4/10, slow push-in, 5s clips.
SOUND: One voice per character: ElevenLabs "Milo-warm", 0.65 stability. Rain -18dB; piano 72 BPM, same 8-bar loop; mix -18/-24/-12dB.
SCENES - Milo & the Rain Lantern: S1 walks alone in rain, lantern unlit, grey-blue light. S2 lantern glows warm gold, rain turns to sparkles, piano swells. S3 shares light with friends under one big umbrella.
CARRY-OVER: Last frame = next scene's first frame. Check each render: seed, sheet, voice ID, music loop. If Milo drifts, regenerate from the reference image."""

def main():
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {out}: {len(ENTRY)} chars")

if __name__ == "__main__":
    main()
