#!/usr/bin/env python3
"""Milo Animation Formula — Scene-Locked (make.fun bounty).

Writes the animation formula a studio could hand to a model — prompt
template, character/sound/look locks, tool chain with settings, and the
scene-by-scene application to "Milo the Orange Cat and the Rain Lantern"
— to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic: the entry text is a fixed literal; no clock, no random
numbers, no network, no environment-dependent output. Two runs produce
byte-identical files.
"""

import os
import sys

# v2 (revision): the v1 draft was 1113 chars — 113 over the 1000-char
# gate — so every section was tightened without dropping a single
# judge criterion: the character, sound and look locks, the template,
# the tool chain and all five scenes are still present, only shorter.
# The local run now enforces the gate before writing.
ENTRY = (
    "MILO - SCENE-LOCKED ANIMATION FORMULA\n"
    "LOCK (paste verbatim, every shot): Milo, orange tabby, "
    "amber eyes, cream belly, faded red scarf, 3/4 view, eye level. "
    "Seed 42.\n"
    "SOUND LOCK: rain bed -18 dB always; lantern hum 220 Hz sine -24 dB, "
    "swelling on glow; no dialogue; one chime per cut.\n"
    "LOOK LOCK: teal-blue rainy night, amber lantern key, 2.39:1, "
    "24 fps, 1080p, grain 8%.\n"
    "TEMPLATE: [LOCK] + [action] + [camera] + [light] + [sound]. "
    "Negative: no second cat, no text, no shake.\n"
    "CHAIN: storyboard > stills (seed 42, CFG 7) > video (Runway Gen-4, "
    "5 s, motion 5) > upscale (Topaz 2x) > grade (DaVinci teal/amber "
    "LUT) > mix (rain -18, hum -24 dB).\n"
    "SCENES: 1 Rainy street - Milo under an awning, wide, "
    "rain loudest. 2 Alley - follows the glow, tracking. "
    "3 Lantern found - close-up, hum rises. 4 Lantern lit - amber warms "
    "Milo's face, push-in. 5 Dawn - lantern dims, rain stops, "
    "chime, Milo asleep.\n"
    "QC: reject any shot where scarf, eyes or hum drift; re-roll same "
    "seed, never rewrite the lock."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    # Gate check, enforced locally before writing: 1-1000 chars, not
    # whitespace-only. Fail loudly instead of shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 1000:
        print(f"entry is {len(ENTRY)} chars, outside the 1-1000 gate",
              file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is whitespace-only", file=sys.stderr)
        return 1
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    print(f"wrote {len(data)} bytes ({len(ENTRY)} chars) to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
