#Importing the recipes functions from recipes file
from recipes import load_recipes, view_recipe, upload_recipe
# Step 1, main menu, enter into the different areas of the application
def main_menu():
  # keeps asking until user enters a valid menu choice
  print ("Welcome to Pantry Helper!")
  on = True
  print ("1. View items in pantry \n 2. Manage pantry (add/find/update) \n 3. Go to grocery store \n 4. Upload a recipe \n 5. View recipes \n 6. What can I cook? \n 7. Save and Exit") 
  while on:
    choice = input("Please choose from the options by entering the corresponding number")
    if choice == "1":
      view_pantry(pantry)
    elif choice == "2":
      pantry_menu(pantry)
    elif choice == "3":
      grocery_store(grocery)
    elif choice == "4":
      upload_recipe(upload)
    elif choice == "5":
      view_recipe(view)
    elif choice == "6":
      cooker(cook)
    else:
      print ("Goodbye!")
      on = False

#Loads the recipes and runs the program
recipes = load_recipes()
upload = recipes
view = recipes



main_menu()
    
    
