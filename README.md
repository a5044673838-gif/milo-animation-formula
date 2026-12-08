# milo-animation-formula

[![u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/a5044673838-gif/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/a5044673838-gif/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A scene-locked animation formula for AI video of "Milo the Orange Cat and the Rain Lantern": one fixed character block pasted into every scene prompt, a sound lock that carries the rain and the lantern's hum across all five beats, and a concrete tool chain with settings, from rainy street to lantern glow.

The formula:

```
MILO ANIMATION FORMULA: Milo the Orange Cat and the Rain Lantern.

CHARACTER LOCK — paste into every scene: Milo, ginger-orange tabby cat, dense fur, round face, green eyes, pink nose, white chest, head:body 1:1.2. Same cat every shot. Sheet first, seed 42; check every cut.

SCENES: 1 Rainy street — neon sign, wet cobbles, cold blue rain. 2 Alley puddle: reflection, ears back, drizzle slows. 3 Lantern shop: amber glow, lanterns, eyes light up. 4 Lantern lit: lifts the lantern, gold halo, rain sparkles. 5 Dawn street: glow fades, dry pavement, walks on.

SOUND LOCK: rain -18 dB throughout; lantern hum 220 Hz, -24 dB; piano C-Am-F-G, 72 BPM, same stems every scene; no dialogue, one meow, beat 2.

WORKFLOW: storyboard > Midjourney v6 sheet, seed 42 > Runway Gen-3, 24 fps, 1280x720, motion 5, locked camera > Topaz 2x > DaVinci: teal shadows, amber highlights, grain 12.

QUALITY: key 3200K, rim 6500K, f/2.8 look; reject morphing paws, drifting fur.
```

## Run it

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes the formula to `out/entry.txt`.
