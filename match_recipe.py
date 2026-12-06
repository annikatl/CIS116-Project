def match_recipe(pantry,recipe):
  missing =[]
  matched = []

  ingredients = recipe["ingredients"]

  for item in recipe["ingredients"]:
    required = ingredients[item]["quantity"]
    
    if item in pantry:
      available = pantry[item]["quantity"]

      if item in pantry and pantry[item]["quantity"] >= required:
        matched.append(item)
      else:
        missing.append(item)
      
  return matched, missing
