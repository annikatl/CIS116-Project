# when they leave the store, everything is added to the pantry
def grocery_store(pantry):
  cart = {}
  print("Welcome to the grocery store! Type 'done' to leave.")
  item = input("What did you buy? ").strip().lower()
  while item != "done":
    if item != "":
      quantity = 0
      while quantity <= 0:
        try:
          quantity = float(input("Quantity: "))
          if quantity <= 0:
            print("Quantity must be positive.")
        except ValueError:
          print("Please enter a number.")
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
