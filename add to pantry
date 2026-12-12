def add_to_pantry(pantry, name, quantity, unit):
# adds an item to the pantry, returns false if the item exists with a different unit
  if name in pantry:
    if pantry[name]["unit"] != unit:
      return False
    pantry[name]["quantity"] += quantity
  else:
    pantry[name] = {"quantity": quantity, "unit": unit}
  return True

def get_positive_number(prompt):
# keeps asking until the user enters a number greater than 0
  while True:
    text = input(prompt).strip()
    try:
      value = float(text)
    except ValueError:
      print("Please enter a number")
    else:
      if value > 0:
        return value
      print("The amount must be greater than 0")
