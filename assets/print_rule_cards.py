# Run to generate printable rule cards for R-3
RULES_TEXT = """
GOAL: cheetah
  ← is_carnivore AND tawny_color AND dark_spots

GOAL: is_carnivore
  ← eats_meat
  ← sharp_teeth AND has_claws AND forward_eyes
"""
print(RULES_TEXT)
with open("rule_card.txt","w") as f:
    f.write(RULES_TEXT)
print("Saved to rule_card.txt")
