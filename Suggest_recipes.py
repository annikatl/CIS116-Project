from match_recipe import match_recipe


def suggest_recipes(pantry, recipes):
    suggestions = []

    for recipe in recipes:
        matched, missing = match_recipe(pantry, recipe)

        suggestions.append({
            "name": recipe["name"],
            "matched": matched,
            "missing": missing
        })

    for i in range(len(suggestions)):
        for j in range(len(suggestions) - 1):
            if len(suggestions[j]["missing"]) > len(suggestions[j + 1]["missing"]):
                suggestions[j], suggestions[j + 1] = suggestions[j + 1], suggestions[j]

    return suggestions
