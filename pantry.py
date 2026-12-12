# runs on startup, tries to open a saved pantry file. if there isn't one, a new one is created
def pantry_by_line(line):
# puts the ingredients and information and stuff into the correct format
  parts = line.strip().split(",")
  if len(parts) != 2 and len(parts) !=3:
    return None
#allows for items without measurement units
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




def start_pantry(filename):
  # loads the pantry from a file or creates a new one, returns the pantry dictionary
  pantry = {}
  try:
    file = open(filename, "r")
  except FileNotFoundError:
    # makes and empty file so it exists
    file = open(filename, "w")
    file.close()
    print ("No saved pantry found. Starting a new one")
    return pantry

  for line in file:
    if line.strip() != "":
      result = pantry_by_line(line)
      if result is None:
        print (f"Skipping bad line in {filename}: {line.strip()}")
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


#  asks for a positive number until the user types one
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
