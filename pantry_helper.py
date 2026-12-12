# Pantry Helper - Group 4: Annika, Matias, Piper
# CIS116 HW 5 - final program (all parts in one file)


# ---------------- PANTRY ----------------

# puts the ingredients and information into the correct format
def pantry_by_line(line):
  parts = line.strip().split(",")
  if len(parts) != 2 and len(parts) != 3:
    return None
  # allows for items without measurement units
  name = parts[0].strip().lower()
  unit = "count"
  if len(parts) == 3 and parts[2].strip() != "":
    unit = parts[2].strip().lower()
  try:
    quantity = float(parts[1])
  except ValueError:
    return None
  if name == "" or quantity <= 0:
    return None
  return name, quantity, unit


# loads the pantry from a file or creates a new one, returns the pantry dictionary
def start_pantry(filename):
  pantry = {}
  try:
    file = open(filename, "r")
  except FileNotFoundError:
    # makes an empty file so it exists
    file = open(filename, "w")
    file.close()
    print("No saved pantry found. Starting a new one")
    return pantry

  for line in file:
    if line.strip() != "":
      result = pantry_by_line(line)
      if result is None:
        print(f"Skipping bad line in {filename}: {line.strip()}")
      else:
        name, quantity, unit = result
        pantry[name] = {"quantity": quantity, "unit": unit}

  file.close()
  print(f"Loaded {len(pantry)} item(s) from {filename}.")
  return pantry


# shows every item in the pantry
def view_pantry(pantry):
  if len(pantry) == 0:
    print("The pantry is empty.")
    return
  print("Pantry items:")
  for name in pantry:
    print("-", name + ":", pantry[name]["quantity"], pantry[name]["unit"])


# asks for a positive number until the user types one
def ask_quantity():
  while True:
    try:
      quantity = float(input("Quantity: "))
      if quantity > 0:
        return quantity
      print("Quantity must be positive.")
    except ValueError:
      print("Please enter a number.")


# menu to add, find, update and remove pantry items
def pantry_menu(pantry):
  on = True
  while on:
    print("\n1. Add item \n2. Find item \n3. Update item \n4. Remove item \n5. Back")
    choice = input("Choose an option: ")
    if choice == "1":
      name = input("Item name: ").strip().lower()
      quantity = ask_quantity()
      unit = input("Unit (or leave empty): ").strip().lower()
      if unit == "":
        unit = "count"
      if name in pantry:
        pantry[name]["quantity"] = pantry[name]["quantity"] + quantity
      else:
        pantry[name] = {"quantity": quantity, "unit": unit}
      print(name, "added.")
    elif choice == "2":
      name = input("Item name: ").strip().lower()
      if name in pantry:
        print(name + ":", pantry[name]["quantity"], pantry[name]["unit"])
      else:
        print(name, "is not in the pantry.")
    elif choice == "3":
      name = input("Item name: ").strip().lower()
      if name in pantry:
        pantry[name]["quantity"] = ask_quantity()
        print(name, "updated.")
      else:
        print(name, "is not in the pantry.")
    elif choice == "4":
      name = input("Item name: ").strip().lower()
      if name in pantry:
        del pantry[name]
        print(name, "removed.")
      else:
        print(name, "is not in the pantry.")
    elif choice == "5":
      on = False
    else:
      print("Invalid choice. Try again.")


# writes the pantry to the file so it is saved for next time
def save_pantry(pantry, filename):
  file = open(filename, "w")
  for name in pantry:
    file.write(name + "," + str(pantry[name]["quantity"]) + "," + pantry[name]["unit"] + "\n")
  file.close()
  print("Pantry saved.")


# ---------------- GROCERY STORE ----------------

# the user adds what they bought, when they leave everything goes to the pantry
def grocery_store(pantry):
  cart = {}
  print("Welcome to the grocery store! Type 'done' to leave.")
  item = input("What did you buy? ").strip().lower()
  while item != "done":
    if item != "":
      quantity = ask_quantity()
      unit = input("Unit (or leave empty): ").strip().lower()
      if unit == "":
        unit = "count"
      if item in cart:
        cart[item]["quantity"] = cart[item]["quantity"] + quantity
      else:
        cart[item] = {"quantity": quantity, "unit": unit}
    item = input("What did you buy? ").strip().lower()

  for item in cart:
    if item in pantry:
      pantry[item]["quantity"] = pantry[item]["quantity"] + cart[item]["quantity"]
    else:
      pantry[item] = cart[item]
  print(len(cart), "item(s) added to the pantry.")


# ---------------- RECIPES ----------------

# reads every recipe file listed in recipe_list.txt and returns a list of recipes
def load_recipes():
  recipes = []
  try:
    list_file = open("recipes/recipe_list.txt", "r")
  except FileNotFoundError:
    print("No recipes found.")
    return recipes

  for file_name in list_file:
    file_name = file_name.strip()
    if file_name != "":
      recipe = read_recipe("recipes/" + file_name)
      recipes.append(recipe)
  list_file.close()
  return recipes


# reads one recipe file and returns it as a dictionary
def read_recipe(file_path):
  recipe = {"name": "", "ingredients": {}, "instructions": []}
  section = ""

  file = open(file_path, "r")
  for line in file:
    line = line.strip()
    if line == "":
      continue
    if line.startswith("name:"):
      recipe["name"] = line[5:].strip()
    elif line == "ingredients:":
      section = "ingredients"
    elif line == "instructions:":
      section = "instructions"
    elif section == "ingredients":
      parts = line.split(":")
      item = parts[0].strip().lower()
      amount = parts[1].split()
      quantity = float(amount[0])
      unit = ""
      if len(amount) > 1:
        unit = amount[1]
      recipe["ingredients"][item] = {"quantity": quantity, "unit": unit}
    elif section == "instructions":
      recipe["instructions"].append(line)
  file.close()
  return recipe


# shows the list of recipes and prints the one the user picks
def view_recipe(recipes):
  if len(recipes) == 0:
    print("There are no recipes yet.")
    return

  for i in range(len(recipes)):
    print(i + 1, recipes[i]["name"])

  choice = input("Choose a recipe number: ")
  while not choice.isdigit() or int(choice) < 1 or int(choice) > len(recipes):
    choice = input("Invalid. Choose a recipe number: ")

  recipe = recipes[int(choice) - 1]
  print("\n" + recipe["name"])
  print("Ingredients:")
  for item in recipe["ingredients"]:
    quantity = recipe["ingredients"][item]["quantity"]
    unit = recipe["ingredients"][item]["unit"]
    print("-", item + ":", quantity, unit)
  print("Instructions:")
  for step in recipe["instructions"]:
    print("-", step)


# asks the user for a new recipe, saves it as a file and adds it to the list
def upload_recipe(recipes):
  name = input("Recipe name: ").strip()
  while name == "":
    name = input("Name can't be empty. Recipe name: ").strip()

  ingredients = {}
  item = input("Ingredient (or 'done'): ").strip().lower()
  while item != "done":
    if item != "":
      quantity = ask_quantity()
      unit = input("Unit (lb, cup, tsp... or leave empty): ").strip()
      ingredients[item] = {"quantity": quantity, "unit": unit}
    item = input("Ingredient (or 'done'): ").strip().lower()

  instructions = []
  step = input("Instruction step (or 'done'): ").strip()
  while step != "done":
    if step != "":
      instructions.append(step)
    step = input("Instruction step (or 'done'): ").strip()

  file = open("recipes/" + name + ".txt", "w")
  file.write("name: " + name + "\n")
  file.write("ingredients:\n")
  for item in ingredients:
    file.write(item + ": " + str(ingredients[item]["quantity"]) + " " + ingredients[item]["unit"] + "\n")
  file.write("instructions:\n")
  for step in instructions:
    file.write(step + "\n")
  file.close()

  list_file = open("recipes/recipe_list.txt", "a")
  list_file.write(name + ".txt\n")
  list_file.close()

  recipes.append({"name": name, "ingredients": ingredients, "instructions": instructions})
  print("Recipe saved!")


# ---------------- RECIPE SUGGESTER ----------------

# checks which ingredients of a recipe are in the pantry and which are missing
def match_recipe(pantry, recipe):
  missing = []
  matched = []
  ingredients = recipe["ingredients"]
  for item in ingredients:
    required = ingredients[item]["quantity"]
    if item in pantry and pantry[item]["quantity"] >= required:
      matched.append(item)
    else:
      missing.append(item)
  return matched, missing


# ranks the recipes from fewest missing items to most
def suggest_recipes(pantry, recipes):
  suggestions = []
  for recipe in recipes:
    matched, missing = match_recipe(pantry, recipe)
    suggestions.append({"name": recipe["name"], "matched": matched, "missing": missing})

  for i in range(len(suggestions)):
    for j in range(len(suggestions) - 1):
      if len(suggestions[j]["missing"]) > len(suggestions[j + 1]["missing"]):
        suggestions[j], suggestions[j + 1] = suggestions[j + 1], suggestions[j]
  return suggestions


# compares a recipe with the pantry and returns what is missing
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


# prints the grocery list
def show_grocery_list(grocery):
  if len(grocery) == 0:
    print("You have everything you need!")
    return
  print("Grocery list:")
  for item in grocery:
    print("-", item + ":", grocery[item]["quantity"], grocery[item]["unit"])


# suggests recipes, shows what is missing and cooks the chosen one
def cooker(pantry, recipes):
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


# ---------------- MAIN MENU ----------------

# shows the main menu and sends the user to the different areas
def main_menu(pantry, recipes):
  print("Welcome to Pantry Helper!")
  on = True
  while on:
    print("\n1. View/Manage pantry (add/find/update) \n2. Go to grocery store \n3. Upload a recipe \n4. View recipes \n5. What can I cook? \n6. Save and Exit")
    choice = input("Please choose from the options by entering the corresponding number: ")
    if choice == "1":
      view_pantry(pantry)
      pantry_menu(pantry)
    elif choice == "2":
      grocery_store(pantry)
    elif choice == "3":
      upload_recipe(recipes)
    elif choice == "4":
      view_recipe(recipes)
    elif choice == "5":
      cooker(pantry, recipes)
    elif choice == "6":
      print("Goodbye!")
      on = False
    else:
      print("Invalid choice. Try again.")


# loads everything, runs the program and saves the pantry at the end
pantry = start_pantry("pantry.txt")
recipes = load_recipes()
main_menu(pantry, recipes)
save_pantry(pantry, "pantry.txt")
