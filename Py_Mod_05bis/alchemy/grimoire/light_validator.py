from .light_spellbook import light_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    lower_ingredients = ingredients.lower()
    allowed_ingredients = light_spell_allowed_ingredients()
    if any(ingredient in lower_ingredients
           for ingredient in allowed_ingredients):
        return f"{ingredients} - VALID"
    else:
        return f"{ingredients} - INVALID"
