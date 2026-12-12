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
      result = start_pantry(line)
      if result is None:
        print (f"Skipping bad line in {filename}: {line.strip()}")
      else:
        name, quantity, unit = result
        pantry[name] = {"quantity": quantity, "unit": unit}

  file.close()
  print(f"Loaded {len(pantry)} item(s) from {filename}.")
  return pantry
