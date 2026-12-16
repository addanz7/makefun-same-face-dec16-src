# One Formula, Same Face: A Reusable AI Image Formula

[![make.fun](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/addanz7/makefun-same-face-dec16-src/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/addanz7/makefun-same-face-dec16-src/reward.svg)

A paste-and-fill image prompt formula that locks one named character's face, style, and light across scenes, with asymmetric anchors and a drift checklist.

## Entry

FORMULA — paste, edit only [SCENE]:
[STYLE LOCK] matte 3D illustration, teal+amber palette, fine grain, 4:5.
[FACE LOCK — never edit] Mara Voss, 34, oval face, warm tan skin, dark-brown bob, blunt fringe, thick straight brows, almond hazel eyes, mole on left cheek, crooked front tooth, gold hoop left ear only.
[SCENE: place + outfit + action + expression]
[LIGHT LOCK] soft window light camera-left, warm key, cool shadows, catchlights both eyes.
[NEVER] new face/age/hair, extra moles, right hoop, neon, harsh flash.
SAME MARA ×3:
1) Rainy Lisbon café, mustard coat, laughing over espresso, damp bob tips.
2) Night train, navy sweater, reading, window glow left; same mole/fringe/hoop.
3) Desert market dawn, linen shirt, holding oranges, squinting smile, same tooth.
CHECK: ☐ mole+hoop left side only? ☐ bob/fringe/brows/age same? ☐ light camera-left, warm/cool? ☐ teal+amber, no neon creep? 2+ fails = regenerate, don't retouch face.

## Run

```bash
python3 main.py
```

Writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` and prints it.
