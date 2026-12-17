import os

# A simmer pot that makes the room smell like a quiet cafe.
ENTRY = """Vanilla-Coffee Room Scent (simmer pot, room use only)
Ingredients: 750 ml water; 3 tbsp whole coffee beans, lightly cracked; 2 tsp vanilla extract; 1 tbsp brown sugar; 1 cinnamon stick; 2 strips orange peel; 1 tsp cocoa powder; pinch of salt.
1. Add everything to a small saucepan and bring just to a gentle simmer, never a rolling boil, so the vanilla stays sweet instead of bitter.
2. Turn to the lowest heat, lid ajar, and simmer 20-30 minutes, topping up with 100 ml hot water if it drops below halfway. Never leave unattended.
3. Turn off the heat and let the steam drift through the room; strain and discard after one use. Do not apply to skin.
Scent: warm espresso softened by vanilla, caramelised sugar, cinnamon and a bright orange lift - like a quiet luxury cafe."""
LIMIT = 800

assert 1 <= len(ENTRY) <= LIMIT

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
