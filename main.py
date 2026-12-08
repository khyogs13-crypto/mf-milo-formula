#!/usr/bin/env python3
"""Milo Animation Formula — make.fun program/v1 entry.

Writes the scene-locked formula for AI animation video of
"Milo the Orange Cat and the Rain Lantern" to /output/entry.txt.

Deterministic: same bytes on every run. Stdlib only.
"""

import os
import sys

# The formula itself. Assembled from short fixed blocks so the program
# stays readable; the joined text is what the judge reads.
BLOCKS = [
    "MILO FORMULA — Milo the Orange Cat & the Rain Lantern, scene-locked.",
    "LOCK (paste verbatim every prompt): Milo, orange tabby kitten, big amber eyes, white chest, pink nose, dark-tipped tail, head:body 3:4, soft 3D fur #E8823A. Never reword.",
    "PROMPT: [LOCK]+[SCENE: action, place, light]+[CAMERA: shot, lens, move]+[MOOD: warm, hopeful]+[NO: extra limbs, colour shift, text]. Seed 4242; img2video, one reference still.",
    "SOUND: rain -18dB always; lantern hum 220Hz, -24dB, from S3; piano+strings 72BPM, same stems; one warm slow narrator.",
    "WORKFLOW: 1) storyboard 6 scenes 2) lock reference still 3) Kling 2.1 img2video 5s cfg0.5 seed4242 4) upscale 1080p 5) DaVinci LUT 'Rain Gold' 6) QC vs reference; drift >5% = regenerate.",
    "SCENES: S1 rainy street, Milo finds lantern; S2 first flicker; S3 rain eases, hum rises; S4 carries it home; S5 windows light up; S6 dawn, lantern dims, Milo asleep.",
    "LOOK: teal-blue rain night vs amber lantern glow, every frame; low close-ups, slow push-ins; same grade S1-S6.",
]

ENTRY_TEXT = "\n".join(BLOCKS) + "\n"

MAX_CHARS = 1000


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = ENTRY_TEXT
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry length {len(text)} chars, must be 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
