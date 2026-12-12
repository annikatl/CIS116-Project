# CIS116-Project
Pantry Helper Program for CIS116 HW5 Fall 2026
Application Purpose: Pantry Helper is an application that helps people to cook with the food they already have. It keeps a digital pantry, lets the user record grocery purchases, reads recipes from text files, and suggests what to cook based on what is in the pantry. When a recipe is missing ingredients, the program can build a grocery list and add the missing items to the pantry from the grocery store mode. Primary users are college students and busy households who want to avoid duplicate purchases, reduce food waste, and decide what to eat more easily.

Team members:
Matias Alarcon - My main part of the project was reading and uploading the recipe files. After finishing
that, I also helped with other parts so the whole menu could work.
recipes.py – reads the recipes from the recipes folder, lets the user see a
recipe, and lets the user upload a new recipe. recipe_list.txt – a list with the names of the recipe files so the program knows
which ones to open. pantry.py – I added the functions to see the pantry, add/find/update/remove
items, and save the pantry when you exit. grocery_store.py – you type what you bought and it gets added to the pantry
when you leave the store. grocery_list.py – compares a recipe with the pantry and tells you what you still
need to buy. cooker.py – shows which recipes you can make, and if you have everything it
cooks the recipe and takes the ingredients out of the pantry. Also testing and bug fixes

Piper Morris - developing the recipe matching and recipe suggestion functions. I used lists, dictionaries, loops, and conditional statements to compare the ingredients in the pantry with the ingredients required for each recipe. I also used bubble sort to rank recipes based on the number of missing ingredients. Throughout development, I worked on correcting indentation errors, conditional statements, and measurement unit comparisons. I also participated in testing the entire application to ensure that the functions worked together correctly.
Annika Lindt - created the user-facing side including the main menu, some of the pantry functions like adding/removing items, the print pantry function, and navigation through each of the features. Also created a few sample recipes for testing purposes 

Approved features:
1. Pantry management - view, add, update, and remove items with quantities and units.
2. Grocery store mode: add items to pantry by adding things as you shop and checking out, which automatically adds them to the pantry.
3. Recipe loading: read recipe files from the recipes folder and stores them as dictionaries
4. Recipe suggester: compares each recipe to the pantry, rank recipes by how many ingredients are available, and prints a grocery list of missing items
5. Recipe instructions: print a chosen recipe's ingredients and instructions
6. Saving and loading: the pantry is saved to a file and loaded again next time the program starts

Python version: 3.14.7

Exact run command: Open the main file (pantry_helper.py) from the folder that contains the program files

File descriptions:
pantry_helper.py is the main program. contains the menus and all functions
pantry.csv is the saved pantry data, it is created automatically on the first run if it doesn't exist
recipes/ is the folder containing recipe files
README.md is this file, containing program info

Usage instructions: 
Start the program, it loads pantry.csv, or starts a new file if one doesn't already exist. Use the main menu by typing the number of an option and pressing enter. Viewing the pantry shows everything in the pantry, with options to add, remove items or go to the recipe chooser. The grocery store mode is where you can choose to buy everything a recipe needs, or enter purchased items manually. Purchased items are then added to the pantry. Recipes can be loaded from the recipes folder, view a recipe's ingredients and instructions, and see which recipes you can make with current pantry items. You can choose to save and exit from the main menu which saves the pantry and closes the program. Invalid menu choices and invalid amounts show a message and ask for input again
Pantry file instructions: must have 1 item per line as name,quantity,unit. Have one recipe per .txt file inside the recipes folder. the format should look like the following example
name Recipe name
ingredients
name,quantity,unit
name,quantity,unit
name,quantity,unit
instructions
instruction 1
instruction 2
instruction 3


Known limitations:
- Units are not converted. The pantry and recipes must use the same unit for an item (cups with cups, not cups with oz, etc). The program will not add an item whose unit doesnt match the pantry's
- Ingredient names must match exactly apart from capitalization and extra spaces (tomato and tomatoes are not interchangeable)
- Amounts must be decimals, no fractions
- Units must be one word
- the pantry is saved only when the user chooses save and exit. closing the window early does not guarantee that changes are saved.
- Recipe files must follow a specified format, badly formatted lines are skipped
