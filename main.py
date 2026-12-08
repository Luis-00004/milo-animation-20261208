#!/usr/bin/env python3
"""Milo animation formula entry — stdlib only, deterministic.

Writes the formula to /output/entry.txt (or $MAKEFUN_OUTPUT).
"""

import hashlib
import os
import sys

FORMULA = """MILO - SCENE-LOCKED ANIMATION FORMULA

RIG: Milo is one rigged puppet. Orange tabby, big amber eyes, white chest patch, short tail. One rig file, seed 42, 24fps, 1280x720, same model every shot.

POSE LIBRARY (only poses allowed): P1 sit-watch, P2 walk-slow, P3 crouch, P4 rear-up-reach, P5 curl-sleep. Expressions: E1 curious, E2 worried, E3 warm-smile. Scenes pick from this list only.

PER SCENE: RIG + POSE + CAMERA + LIGHT + AUDIO-SLICE.

COLOUR: indigo rain (1-3) to amber lantern glow (4-5); one LUT, no per-scene grading.

AUDIO BED: record ONE unbroken bed (rain + hum + music), then slice it per scene. Never regenerate per scene; rain and hum cannot drift.

SCENES: 1 Rainy street, P2, wide static, 0:00-0:12. 2 Alley, P3, push-in, 0:12-0:24. 3 Puddle, P1+E1, close-up, 0:24-0:36. 4 Lantern lit, P4+E2, push-in, 0:36-0:48. 5 Glow finale, P5+E3, wide, 0:48-1:00.

WORKFLOW: lock rig, pick poses, render seed 42, slice the one bed, assemble in order. Run it and Milo stays Milo."""


def main() -> int:
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = FORMULA.encode("utf-8")
    with open(out, "wb") as f:
        f.write(data)
    print(f"wrote {out}: {len(data)} bytes, sha256={hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
