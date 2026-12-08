# Milo — Scene-Locked Animation Formula

[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Luis-00004/milo-animation-20261208/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Luis-00004/milo-animation-20261208/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the make.fun bounty **Scene-Locked: The Milo Animation Formula**
(`u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`).

## What it is

A formula for an AI animation video of "Milo the Orange Cat and the Rain
Lantern": a prompt template, a workflow, a tool chain with settings, and a
scene-by-scene application, from the first rainy street to the lantern's glow.

## Angle

**RIG + POSE LIBRARY + SINGLE-TAKE AUDIO BED.** Milo is treated as one
rigged puppet: character lock comes from a finite pose library (5 poses, 3
expressions — scenes pick from the list, never invent a new body shape),
sound lock from one unbroken audio bed recorded once and sliced per scene,
and visuals from one colour script (indigo rain warming to amber lantern
glow) plus one camera grammar (static wide, slow push, close on the lantern).

## The formula

> MILO - SCENE-LOCKED ANIMATION FORMULA
>
> RIG: Milo is one rigged puppet. Orange tabby, big amber eyes, white chest patch, short tail. One rig file, seed 42, 24fps, 1280x720, same model every shot.
>
> POSE LIBRARY (only poses allowed): P1 sit-watch, P2 walk-slow, P3 crouch, P4 rear-up-reach, P5 curl-sleep. Expressions: E1 curious, E2 worried, E3 warm-smile. Scenes pick from this list only.
>
> PER SCENE: RIG + POSE + CAMERA + LIGHT + AUDIO-SLICE.
>
> COLOUR: indigo rain (1-3) to amber lantern glow (4-5); one LUT, no per-scene grading.
>
> AUDIO BED: record ONE unbroken bed (rain + hum + music), then slice it per scene. Never regenerate per scene; rain and hum cannot drift.
>
> SCENES: 1 Rainy street, P2, wide static, 0:00-0:12. 2 Alley, P3, push-in, 0:12-0:24. 3 Puddle, P1+E1, close-up, 0:24-0:36. 4 Lantern lit, P4+E2, push-in, 0:36-0:48. 5 Glow finale, P5+E3, wide, 0:48-1:00.
>
> WORKFLOW: lock rig, pick poses, render seed 42, slice the one bed, assemble in order. Run it and Milo stays Milo.

- Characters: 987
- Bytes: 987 (ASCII-only, no trailing newline)
- sha256: d45dbdb6f594c674916280c4b38f0152a6a5d38efce1a9dcb1086070219c34b2

## Run

```sh
python3 main.py        # writes /output/entry.txt
```

Stdlib only, deterministic: two runs produce byte-identical output.
Entry is 987 characters of ASCII text, inside the 1–1000 character gate.
