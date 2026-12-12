#"What can I cook?" - suggests recipes, shows what is missing and cooks one
from recipes import load_recipes
from Suggest_recipes import suggest_recipes
from grocery_list import make_grocery_list, show_grocery_list


def cooker(pantry):
  recipes = load_recipes()
  if len(recipes) == 0:
    print("There are no recipes yet.")
    return

  suggestions = suggest_recipes(pantry, recipes)
  print("Recipes (best match first):")
  for i in range(len(suggestions)):
    print(i + 1, suggestions[i]["name"], "- missing", len(suggestions[i]["missing"]), "item(s)")

  choice = input("Choose a recipe number: ")
  while not choice.isdigit() or int(choice) < 1 or int(choice) > len(suggestions):
    choice = input("Invalid. Choose a recipe number: ")

  name = suggestions[int(choice) - 1]["name"]
  recipe = {}
  for r in recipes:
    if r["name"] == name:
      recipe = r

  grocery = make_grocery_list(pantry, recipe)
  if len(grocery) > 0:
    print("You can't cook this yet.")
    show_grocery_list(grocery)
    return

  answer = input("You have everything! Cook it now? (y/n): ").strip().lower()
  if answer == "y":
    print("Instructions:")
    for step in recipe["instructions"]:
      print("-", step)
    for item in recipe["ingredients"]:
      pantry[item]["quantity"] = pantry[item]["quantity"] - recipe["ingredients"][item]["quantity"]
      if pantry[item]["quantity"] <= 0:
        del pantry[item]
    print("Enjoy! The ingredients were removed from the pantry.")
