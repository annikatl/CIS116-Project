def load_recipes():
    # reads every recipe file listed in recipe_list.txt and returns a list of recipes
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


def read_recipe(file_path):
    # reads one recipe file and returns it as a dictionary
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


def view_recipe(recipes):
    # shows the list of recipes and prints the one the user picks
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


def upload_recipe(recipes):
    # asks the user for a new recipe, saves it as a file and adds it to the list
    name = input("Recipe name: ").strip()
    while name == "":
        name = input("Name can't be empty. Recipe name: ").strip()

    ingredients = {}
    item = input("Ingredient (or 'done'): ").strip().lower()
    while item != "done":
        quantity = 0
        while quantity <= 0:
            try:
                quantity = float(input("Quantity: "))
                if quantity <= 0:
                    print("Quantity must be positive.")
            except ValueError:
                print("Please enter a number.")
        unit = input("Unit (lb, cup, tsp... or leave empty): ").strip()
        ingredients[item] = {"quantity": quantity, "unit": unit}
        item = input("Ingredient (or 'done'): ").strip().lower()

    instructions = []
    step = input("Instruction step (or 'done'): ").strip()
    while step != "done":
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
