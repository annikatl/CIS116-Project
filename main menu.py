#Importing the recipes functions from recipes file and pantry.
from recipes import load_recipes, view_recipe, upload_recipe
from pantry import start_pantry, view_pantry, pantry_menu, save_pantry
from grocery_store import grocery_store
from cooker import cooker
# Step 1, main menu, enter into the different areas of the application
def main_menu():
  # keeps asking until user enters a valid menu choice
  print ("Welcome to Pantry Helper!")
  on = True
  while on:
    print ("1. View/Manage pantry (add/find/update) \n 2. Go to grocery store \n 3. Upload a recipe \n 4. View recipes \n 5. What can I cook? \n 6. Save and Exit") 
    choice = input("Please choose from the options by entering the corresponding number")
    if choice == "1":
      view_pantry(pantry)
      pantry_menu(pantry)
    elif choice == "2":
      grocery_store(grocery)
    elif choice == "3":
      upload_recipe(upload)
    elif choice == "4":
      view_recipe(view)
    elif choice == "5":
      cooker(cook)
    elif choice == "6":
      print ("Goodbye!")
      on = False
    else:
      print ("Invalid choice. Try again.")

#Loads the recipes and runs the program
recipes = load_recipes()
upload = recipes
view = recipes
pantry = start_pantry("pantry.txt")
grocery= pantry
cook = pantry


main_menu()
save_pantry(pantry, "pantry.txt")

