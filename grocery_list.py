#compares a recipe with the pantry and returns what is missing
def make_grocery_list(pantry, recipe):
  grocery = {}
  for item in recipe["ingredients"]:
    needed = recipe["ingredients"][item]["quantity"]
    unit = recipe["ingredients"][item]["unit"]
    have = 0
    if item in pantry:
      have = pantry[item]["quantity"]
    if have < needed:
      grocery[item] = {"quantity": needed - have, "unit": unit}
  return grocery


#prints the grocery list
def show_grocery_list(grocery):
  if len(grocery) == 0:
    print("You have everything you need!")
    return
  print("Grocery list:")
  for item in grocery:
    print("-", item + ":", grocery[item]["quantity"], grocery[item]["unit"])


#lets the user pick a recipe and shows what they need to buy
def grocery_list_menu(pantry, recipes):
  if len(recipes) == 0:
    print("There are no recipes yet.")
    return {}
  for i in range(len(recipes)):
    print(i + 1, recipes[i]["name"])
  choice = input("Choose a recipe number: ")
  while not choice.isdigit() or int(choice) < 1 or int(choice) > len(recipes):
    choice = input("Invalid. Choose a recipe number: ")
  recipe = recipes[int(choice) - 1]
  grocery = make_grocery_list(pantry, recipe)
  show_grocery_list(grocery)
  return grocery
