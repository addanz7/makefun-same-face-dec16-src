"""Reusable AI image formula locking one face + style + light (<=1000 chars)."""

import os

ENTRY = """FORMULA — paste, edit only [SCENE]:
[STYLE LOCK] matte 3D illustration, teal+amber palette, fine grain, 4:5.
[FACE LOCK — never edit] Mara Voss, 34, oval face, warm tan skin, dark-brown bob, blunt fringe, thick straight brows, almond hazel eyes, mole on left cheek, crooked front tooth, gold hoop left ear only.
[SCENE: place + outfit + action + expression]
[LIGHT LOCK] soft window light camera-left, warm key, cool shadows, catchlights both eyes.
[NEVER] new face/age/hair, extra moles, right hoop, neon, harsh flash.
SAME MARA ×3:
1) Rainy Lisbon café, mustard coat, laughing over espresso, damp bob tips.
2) Night train, navy sweater, reading, window glow left; same mole/fringe/hoop.
3) Desert market dawn, linen shirt, holding oranges, squinting smile, same tooth.
CHECK: ☐ mole+hoop left side only? ☐ bob/fringe/brows/age same? ☐ light camera-left, warm/cool? ☐ teal+amber, no neon creep? 2+ fails = regenerate, don't retouch face."""

assert len(ENTRY) <= 1000, f"entry too long: {len(ENTRY)} chars"
assert ENTRY == ENTRY.strip() and ENTRY
for token in ("[FACE LOCK", "[STYLE LOCK]", "[LIGHT LOCK]", "[SCENE:", "Mara Voss", "CHECK:"):
    assert token in ENTRY, f"missing required part: {token}"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
