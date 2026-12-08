# Scene-Locked: The Milo Animation Formula

[![Competition](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/b/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Kopler12/kopler-milo-animation-formula/rank.svg)](https://make.fun/b/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![Reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Kopler12/kopler-milo-animation-formula/reward.svg)](https://make.fun/b/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A scene-locked animation formula a studio can hand straight to a model to keep
**Milo the Orange Cat and the Rain Lantern** identical — design, sound and look —
from the first rainy street to the lantern's final glow.

## What the formula locks

- **Character lock, pasted verbatim into every prompt:** orange tabby, amber eyes,
  cream muzzle/chest, torn LEFT ear, red collar with brass bell, stocky build,
  head = 1/3 of body. The lantern is equally fixed: squat brass, etched fish
  motif, 2700K amber glow, never changing size.
- **Prompt template:** `[LOCKS] + S{n}:{place; weather; ONE beat} + camera{shot,
  35mm, slow move}` plus a negative list (no new markings, no collar recolour,
  no extra cats, no text, no glow shift).
- **Tool chain with concrete settings:** frozen hero frames, seed and reference
  IDs → keyframes via img2img denoise 0.35, character LoRA 0.8, IP-Adapter 0.7,
  CFG 7 → first-to-last-frame animation at 24fps, motion strength 0.55 → any
  ear/collar/glow drift means reshooting that shot only.
- **Scene-by-scene application:** rainy street (lantern dark) → the nudge and
  first flicker → steady glow with moths → the carry home past puddles → dawn,
  the glow fading last beside a sleeping Milo.
- **Sound lock:** the same stems in every scene — rain bed at -18dB, the bell
  only on head-turns, a 120Hz hum under the glow, and music withheld until
  scene 4 (solo piano, 72bpm).

## Running

```bash
python3 main.py   # writes the formula (998 chars) to /output/entry.txt
```

Standard library only. MIT licensed.
