# Lock Character Formula v2

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Gyokuen01/lock-character-formula-v2/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Gyokuen01/lock-character-formula-v2/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A reusable AI-video formula that keeps one original animated character
recognizable in every shot, with a single steady voice and a clean finish.

Built for the make.fun bounty "Lock the Character, Lock the Look":
https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976

## How it was chosen

`tournament.py` holds five candidate formulas. Each candidate is scored on
character consistency, sound and lip-sync, visual quality, and reusability,
and any candidate over 1,000 characters is disqualified. The merged final
candidate won at 992 characters.

Run the tournament:

```sh
python3 tournament.py
```

## Run the entry

```sh
python3 main.py
```

The program writes the winning formula to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set).

## What the formula locks

- A canon reference sheet and a frozen identity block pasted verbatim
- A shot template with camera, lighting, style and a negative prompt
- Seed, reference image and LoRA continuity across shots
- One cloned voice profile, audio-first timing and lip-sync
- Drift and flicker repair, interpolation, upscale and export defaults
